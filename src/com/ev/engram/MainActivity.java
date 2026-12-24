package com.ev.engram;

import android.app.Activity;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.res.AssetManager;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.speech.tts.TextToSpeech;
import android.view.HapticFeedbackConstants;
import android.view.View;
import android.view.Window;
import android.view.WindowInsets;
import android.webkit.ConsoleMessage;
import android.webkit.JavascriptInterface;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.window.OnBackInvokedCallback;
import android.window.OnBackInvokedDispatcher;

import org.json.JSONObject;

import java.io.*;
import java.security.MessageDigest;
import java.security.SecureRandom;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class MainActivity extends Activity {
    static final String HOST = "appassets.androidplatform.net";
    static final String ORIGIN = "https://" + HOST;
    static final int REQ_COURSE = 11, REQ_EXPORT = 12, REQ_RESTORE = 13, REQ_DECK = 14, REQ_PICTURE = 15;

    private WebView web;
    private CourseStore store;
    private final ExecutorService io = Executors.newSingleThreadExecutor();
    private final Handler ui = new Handler(Looper.getMainLooper());
    private volatile String token = "";
    private volatile boolean booted = false;
    private float density = 1f;
    private int insetTop, insetBottom, insetKb;
    private final Map<Integer, Integer> requestCb = new HashMap<>();
    private String pendingBackupState, pendingDeck;
    private ValueCallback<Uri[]> pickCb;
    private final java.util.ArrayList<String> pendingImports = new java.util.ArrayList<>(); // done before the page was ready; guarded by itself
    private OnBackInvokedCallback backCb;
    // text-to-speech for language courses (uses whatever TTS engine is installed; none is bundled)
    private TextToSpeech tts;
    private volatile int ttsState = 0; // 0 not started, 1 starting, 2 ready, -1 no engine
    /* Other installed speech engines, so a course in a language the default engine lacks can still be spoken. */
    private final java.util.Map<String, TextToSpeech> others = new java.util.concurrent.ConcurrentHashMap<>();
    private final java.util.Map<String, Integer> otherState = new java.util.concurrent.ConcurrentHashMap<>();
    private TextToSpeech lastUsed;
    private volatile String[] pendingSpeech;

    @Override
    protected void onResume() {
        super.onResume();
        // opening the app answers the reminder: clear it from the shade
        try { ((android.app.NotificationManager) getSystemService(NOTIFICATION_SERVICE)).cancel(1); } catch (Exception ignored) { }
    }

    @Override
    protected void onCreate(Bundle saved) {
        super.onCreate(saved);
        if (saved != null) pendingDeck = saved.getString("deck");
        store = new CourseStore(getFilesDir());
        density = getResources().getDisplayMetrics().density;

        Window w = getWindow();
        w.setStatusBarColor(Color.TRANSPARENT);
        w.setNavigationBarColor(Color.TRANSPARENT);
        w.setNavigationBarContrastEnforced(false);

        web = new WebView(this);
        web.setBackgroundColor(Color.parseColor("#04091A")); // Duskfall backdrop top, so nothing flashes before the page paints
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setSupportZoom(false);
        s.setBuiltInZoomControls(false);
        s.setTextZoom(100);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setCacheMode(WebSettings.LOAD_NO_CACHE);
        s.setSupportMultipleWindows(false);
        s.setJavaScriptCanOpenWindowsAutomatically(false);
        s.setSafeBrowsingEnabled(false);
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setVerticalScrollBarEnabled(false);
        web.setHapticFeedbackEnabled(true);
        web.addJavascriptInterface(new Bridge(), "EngramNative");
        web.setWebViewClient(new Client());
        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onConsoleMessage(ConsoleMessage m) {
                if (m.messageLevel() == ConsoleMessage.MessageLevel.ERROR)
                    App.logError(MainActivity.this, "console: " + m.message() + " @ " + m.sourceId() + ":" + m.lineNumber());
                return true;
            }
            @Override
            public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) { // pictures for flashcards
                if (pickCb != null) pickCb.onReceiveValue(null);
                pickCb = cb;
                Intent i = new Intent(Intent.ACTION_GET_CONTENT);
                i.addCategory(Intent.CATEGORY_OPENABLE);
                i.setType("image/*");
                i.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, p.getMode() == FileChooserParams.MODE_OPEN_MULTIPLE);
                try { startActivityForResult(i, REQ_PICTURE); return true; }
                catch (Exception e) { pickCb = null; App.logError(MainActivity.this, "picture: " + e); return false; }
            }
        });
        setContentView(web);
        web.setDefaultFocusHighlightEnabled(false); // the page shows its own focus
        web.requestFocus(); // keys work before the first click
        w.setDecorFitsSystemWindows(false);
        web.setOnApplyWindowInsetsListener(new View.OnApplyWindowInsetsListener() {
            @Override
            public WindowInsets onApplyWindowInsets(View v, WindowInsets in) {
                android.graphics.Insets bars = in.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout());
                android.graphics.Insets ime = in.getInsets(WindowInsets.Type.ime());
                insetTop = Math.round(bars.top / density);
                insetBottom = Math.round(bars.bottom / density);
                insetKb = Math.max(0, Math.round((ime.bottom - bars.bottom) / density));
                pushInsets();
                return in;
            }
        });

        if (Build.VERSION.SDK_INT >= 33) {
            backCb = new OnBackInvokedCallback() {
                @Override public void onBackInvoked() { handleBack(); }
            };
            getOnBackInvokedDispatcher().registerOnBackInvokedCallback(OnBackInvokedDispatcher.PRIORITY_DEFAULT, backCb);
        }

        // reopened from Recents or after Android closed it: that file was imported the first time, and importing it again could undo later changes
        if (saved == null && (getIntent().getFlags() & Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY) == 0) handleIntent(getIntent());
        web.loadUrl(ORIGIN + "/app/index.html");
    }

    @SuppressWarnings("deprecation")
    @Override
    public void onBackPressed() { handleBack(); }

    private void handleBack() {
        if (!booted || web == null) { finish(); return; }
        web.evaluateJavascript("(function(){try{return Engram.back()}catch(e){return false}})()", new ValueCallback<String>() {
            @Override public void onReceiveValue(String v) { if (!"true".equals(v)) finish(); }
        });
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        handleIntent(intent);
    }

    @Override
    protected void onPause() {
        super.onPause();
        if (booted && web != null) web.evaluateJavascript("window.Engram && Engram.leaving && Engram.leaving()", null); // closing a window can end the app before the page hears of it
        WidgetProvider.updateAll(this);
    }

    /** Android may close the app while the file picker is open: remember which deck was being saved. */
    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        out.putString("deck", pendingDeck);
    }

    /** A window can move to a screen with another scale. */
    @Override
    public void onConfigurationChanged(android.content.res.Configuration c) {
        super.onConfigurationChanged(c);
        density = getResources().getDisplayMetrics().density;
        if (web != null) web.requestApplyInsets();
    }

    @Override
    protected void onDestroy() {
        if (Build.VERSION.SDK_INT >= 33 && backCb != null) getOnBackInvokedDispatcher().unregisterOnBackInvokedCallback(backCb);
        if (tts != null) { tts.stop(); tts.shutdown(); tts = null; }
        for (TextToSpeech t : others.values()) { try { t.stop(); t.shutdown(); } catch (Exception ignored) { } }
        others.clear();
        if (web != null) { web.removeJavascriptInterface("EngramNative"); web.destroy(); }
        io.shutdown();
        super.onDestroy();
    }

    private void pushInsets() {
        if (!booted || web == null) return;
        web.evaluateJavascript("Engram.insets(" + insetTop + "," + insetBottom + "," + insetKb + ")", null);
    }

    /* ---------------- Opening zips from other apps ---------------- */
    private void handleIntent(Intent intent) {
        if (intent == null) return;
        final java.util.List<Uri> files = files(intent);
        if (files.isEmpty()) return;
        intent.setAction(Intent.ACTION_MAIN); // don't re-import on recreate
        io.execute(new Runnable() {
            @Override public void run() {
                if (files.size() == 1) { deliverImport(importFromUri(files.get(0)).toString()); return; }
                org.json.JSONArray all = new org.json.JSONArray(); // each on its own: one bad file doesn't end the rest
                for (Uri u : files) {
                    JSONObject r = importFromUri(u);
                    try { r.put("file", nameOf(u)); } catch (org.json.JSONException ignored) { }
                    all.put(r);
                }
                try { deliverImport(new JSONObject().put("ok", true).put("many", all).toString()); } catch (org.json.JSONException ignored) { }
            }
        });
    }

    private String nameOf(Uri u) {
        try (android.database.Cursor c = getContentResolver().query(u, new String[]{ android.provider.OpenableColumns.DISPLAY_NAME }, null, null, null)) {
            if (c != null && c.moveToFirst() && c.getString(0) != null) return c.getString(0);
        } catch (Exception ignored) { }
        return String.valueOf(u.getLastPathSegment());
    }

    /** What another app opened with Engram or shared to it. */
    @SuppressWarnings("deprecation")
    static java.util.List<Uri> files(Intent i) {
        java.util.LinkedHashSet<Uri> out = new java.util.LinkedHashSet<>();
        String act = i.getAction();
        if (Intent.ACTION_VIEW.equals(act)) out.add(i.getData());
        else if (Intent.ACTION_SEND.equals(act) || Intent.ACTION_SEND_MULTIPLE.equals(act)) {
            if (Intent.ACTION_SEND.equals(act)) out.add(sendStream(i));
            else {
                java.util.ArrayList<?> l = null;
                try { l = i.getParcelableArrayListExtra(Intent.EXTRA_STREAM); } catch (RuntimeException ignored) { }
                if (l != null) for (Object o : l) if (o instanceof Uri) out.add((Uri) o);
            }
            out.remove(null);
            android.content.ClipData c = i.getClipData(); // some apps only fill in the newer list
            if (out.isEmpty() && c != null) for (int k = 0; k < c.getItemCount(); k++) out.add(c.getItemAt(k).getUri());
        }
        out.remove(null);
        return new java.util.ArrayList<>(out);
    }

    private void deliverImport(String r) {
        if (booted) {
            final String js = "Engram.afterImport(" + r + ")";
            ui.post(new Runnable() { @Override public void run() { if (web != null) web.evaluateJavascript(js, null); } });
        } else synchronized (pendingImports) { pendingImports.add(r); }
    }

    @SuppressWarnings("deprecation")
    private static Uri sendStream(Intent i) {
        Object o = i.getParcelableExtra(Intent.EXTRA_STREAM);
        return o instanceof Uri ? (Uri) o : null;
    }

    private JSONObject importFromUri(Uri uri) {
        File tmp = new File(getCacheDir(), "import-" + System.nanoTime() + ".zip");
        try {
            try (InputStream in = getContentResolver().openInputStream(uri); OutputStream out = new FileOutputStream(tmp)) {
                if (in == null) throw new IOException("Could not open the file");
                byte[] b = new byte[65536]; int r;
                while ((r = in.read(b)) > 0) out.write(b, 0, r);
            }
            return store.importZip(tmp);
        } catch (Exception e) {
            JSONObject o = new JSONObject();
            try { o.put("ok", false); o.put("error", "Couldn't read the file: " + CourseStore.why(e)); } catch (Exception ignored) { }
            return o;
        } finally {
            tmp.delete();
        }
    }

    /* ---------------- Activity results ---------------- */
    @Override
    protected void onActivityResult(int req, int code, final Intent data) {
        super.onActivityResult(req, code, data);
        if (req == REQ_PICTURE) {
            ValueCallback<Uri[]> p = pickCb; pickCb = null;
            if (p == null) return;
            Uri[] got = null;
            if (code == RESULT_OK && data != null) {
                android.content.ClipData c = data.getClipData();
                if (c != null && c.getItemCount() > 0) { got = new Uri[c.getItemCount()]; for (int i = 0; i < got.length; i++) got[i] = c.getItemAt(i).getUri(); }
                else if (data.getData() != null) got = new Uri[]{ data.getData() };
            }
            p.onReceiveValue(got);
            return;
        }
        final Integer cb = requestCb.remove(req);
        final Uri uri = data != null ? data.getData() : null;
        if (cb == null) {
            if (req == REQ_COURSE && code == RESULT_OK && uri != null)
                io.execute(new Runnable() { @Override public void run() { deliverImport(importFromUri(uri).toString()); } });
            // the app was closed behind the picker: the empty file it made still gets its contents
            if ((req != REQ_EXPORT && req != REQ_DECK) || code != RESULT_OK || uri == null) return;
        }
        if (code != RESULT_OK || uri == null) { callback(cb, "{\"ok\":false,\"cancelled\":true}"); return; }
        if (req == REQ_COURSE) {
            io.execute(new Runnable() { @Override public void run() { callback(cb, importFromUri(uri).toString()); } });
        } else if (req == REQ_EXPORT) {
            final String state = pendingBackupState != null ? pendingBackupState : store.readState(); pendingBackupState = null;
            io.execute(new Runnable() {
                @Override public void run() {
                    try (OutputStream os = getContentResolver().openOutputStream(uri, "wt")) {
                        store.exportBackup(state, os);
                        callback(cb, "{\"ok\":true}");
                    } catch (Exception e) { callback(cb, err(e)); }
                }
            });
        } else if (req == REQ_DECK) {
            final String id = pendingDeck; pendingDeck = null;
            io.execute(new Runnable() {
                @Override public void run() {
                    try (OutputStream os = getContentResolver().openOutputStream(uri, "wt")) { store.exportDeck(String.valueOf(id), os); }
                    catch (Exception e) { callback(cb, err(e)); return; }
                    callback(cb, "{\"ok\":true}");
                }
            });
        } else if (req == REQ_RESTORE) {
            io.execute(new Runnable() {
                @Override public void run() {
                    File tmp = new File(getCacheDir(), "restore-" + System.nanoTime() + ".zip");
                    try {
                        try (InputStream in = getContentResolver().openInputStream(uri); OutputStream out = new FileOutputStream(tmp)) {
                            byte[] b = new byte[65536]; int r; while ((r = in.read(b)) > 0) out.write(b, 0, r);
                        }
                        String state = store.importBackup(tmp);
                        JSONObject o = new JSONObject(); o.put("ok", true); o.put("state", state);
                        callback(cb, o.toString());
                    } catch (Exception e) { callback(cb, err(e)); }
                    finally { tmp.delete(); }
                }
            });
        }
    }

    /** A full backup in Download/Engram, where it outlives the app itself. Needs no permission: Android lets an app add its own downloads. */
    private void autoBackup(String state, String name) throws Exception {
        if (!name.matches("engram-auto-[0-9-]+\\.zip")) throw new java.io.IOException("Bad backup name");
        android.content.ContentResolver cr = getContentResolver();
        Uri base = android.provider.MediaStore.Downloads.EXTERNAL_CONTENT_URI;
        android.content.ContentValues v = new android.content.ContentValues();
        v.put("_display_name", name); v.put("mime_type", "application/zip"); v.put("relative_path", "Download/Engram"); v.put("is_pending", 1);
        Uri u = cr.insert(base, v);
        if (u == null) throw new java.io.IOException("Android refused the file");
        try (OutputStream os = cr.openOutputStream(u, "w")) { store.exportBackup(state, os); }
        catch (Exception e) { cr.delete(u, null, null); throw e; }
        v.clear(); v.put("is_pending", 0); cr.update(u, v, null, null);
        java.util.List<Long> ids = new java.util.ArrayList<>(), sizes = new java.util.ArrayList<>(); java.util.List<String> names = new java.util.ArrayList<>();
        try (android.database.Cursor c = cr.query(base, new String[]{"_id", "_display_name", "_size"}, "_display_name LIKE 'engram-auto-%' AND owner_package_name = ?", new String[]{getPackageName()}, null)) {
            while (c != null && c.moveToNext()) { ids.add(c.getLong(0)); names.add(c.getString(1)); sizes.add(c.getLong(2)); }
        }
        for (int i : CourseStore.oldBackups(names, sizes)) cr.delete(android.content.ContentUris.withAppendedId(base, ids.get(i)), null, null);
    }

    private static String err(Exception e) {
        JSONObject o = new JSONObject();
        try { o.put("ok", false); o.put("error", CourseStore.why(e)); } catch (Exception ignored) { }
        return o.toString();
    }

    private void callback(final Integer id, final String json) {
        if (id == null) return; // the page that asked is gone
        final String js = "window.__engramCb(" + id + "," + json + ")";
        ui.post(new Runnable() { @Override public void run() { if (web != null) web.evaluateJavascript(js, null); } });
    }

    /* ---------------- Serving app + course files ---------------- */
    private class Client extends WebViewClient {
        @Override
        public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest req) {
            Uri u = req.getUrl();
            String scheme = u.getScheme();
            if ("data".equals(scheme) || "blob".equals(scheme) || "about".equals(scheme)) return null; // handled by WebView itself, never network
            if (!"https".equals(scheme) || !HOST.equals(u.getHost())) return blocked();
            String path = u.getPath() == null ? "" : u.getPath();
            try {
                InputStream in = null;
                String file = path;
                if (path.startsWith("/app/")) { file = path.substring(5); in = asset("web/" + file); }
                else if (path.startsWith("/sdk/")) { file = path.substring(5); in = asset("sdk/" + file); }
                else if (path.startsWith("/courses/")) {
                    String rest = path.substring(9);
                    int slash = rest.indexOf('/');
                    if (slash > 0) {
                        File f = store.resolve(rest.substring(0, slash), rest.substring(slash + 1));
                        if (f != null) { file = f.getName(); in = new BufferedInputStream(new FileInputStream(f)); }
                    }
                }
                if (in == null) return notFound();
                if ("HEAD".equalsIgnoreCase(req.getMethod())) { in.close(); in = new ByteArrayInputStream(new byte[0]); }
                String mime = mime(file);
                WebResourceResponse r = new WebResourceResponse(mime, mime.startsWith("text/") || mime.endsWith("json") || mime.endsWith("javascript") || mime.endsWith("svg+xml") ? "utf-8" : null, in);
                Map<String, String> h = new HashMap<>();
                h.put("Access-Control-Allow-Origin", "*");
                h.put("Cache-Control", "no-cache");
                h.put("X-Content-Type-Options", "nosniff");
                r.setResponseHeaders(h);
                return r;
            } catch (IOException e) {
                return notFound();
            }
        }

        @Override
        public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest req) {
            Uri u = req.getUrl();
            return !(HOST.equals(u.getHost()) && "https".equals(u.getScheme()));
        }

        @Override
        public void onPageFinished(WebView view, String url) {
            if (url == null || !url.startsWith(ORIGIN + "/app/")) return;
            if (token.isEmpty()) token = newToken();
            booted = true;
            view.evaluateJavascript("window.__engramBoot && window.__engramBoot('" + token + "');Engram.insets(" + insetTop + "," + insetBottom + "," + insetKb + ")", null);
            web.requestApplyInsets();
        }

        @Override
        public boolean onRenderProcessGone(WebView view, RenderProcessGoneDetail detail) {
            App.logError(MainActivity.this, "WebView renderer gone (crash=" + detail.didCrash() + ")");
            if (web == view) {
                ((android.view.ViewGroup) view.getParent()).removeView(view);
                view.destroy();
                web = null;
                recreate();
            }
            return true;
        }
    }

    private InputStream asset(String p) {
        if (p.contains("..")) return null;
        try { return getAssets().open(p, AssetManager.ACCESS_STREAMING); } catch (IOException e) { return null; }
    }

    private static WebResourceResponse notFound() {
        WebResourceResponse r = new WebResourceResponse("text/plain", "utf-8", new ByteArrayInputStream(new byte[0]));
        r.setStatusCodeAndReasonPhrase(404, "Not Found");
        Map<String, String> h = new HashMap<>(); h.put("Access-Control-Allow-Origin", "*"); r.setResponseHeaders(h);
        return r;
    }

    private static WebResourceResponse blocked() {
        WebResourceResponse r = new WebResourceResponse("text/plain", "utf-8", new ByteArrayInputStream(new byte[0]));
        r.setStatusCodeAndReasonPhrase(403, "Offline");
        return r;
    }

    static String mime(String name) {
        String n = name.toLowerCase(Locale.ROOT);
        int dot = n.lastIndexOf('.');
        String ext = dot < 0 ? "" : n.substring(dot + 1);
        switch (ext) {
            case "html": case "htm": return "text/html";
            case "js": case "mjs": return "text/javascript";
            case "css": return "text/css";
            case "json": return "application/json";
            case "txt": case "md": return "text/plain";
            case "svg": return "image/svg+xml";
            case "png": return "image/png";
            case "jpg": case "jpeg": return "image/jpeg";
            case "gif": return "image/gif";
            case "webp": return "image/webp";
            case "avif": return "image/avif";
            case "woff2": return "font/woff2";
            case "woff": return "font/woff";
            case "ttf": return "font/ttf";
            case "otf": return "font/otf";
            case "mp3": return "audio/mpeg";
            case "ogg": case "oga": return "audio/ogg";
            case "wav": return "audio/wav";
            case "m4a": return "audio/mp4";
            case "mp4": return "video/mp4";
            case "webm": return "video/webm";
            case "wasm": return "application/wasm";
            default: return "application/octet-stream";
        }
    }

    private String newToken() {
        byte[] b = new byte[24];
        new SecureRandom().nextBytes(b);
        StringBuilder sb = new StringBuilder();
        for (byte x : b) sb.append(String.format(Locale.ROOT, "%02x", x));
        return sb.toString();
    }

    /* ---------------- JS bridge ---------------- */
    public class Bridge {
        @JavascriptInterface
        public String call(String tok, String method, String argsJson) {
            if (tok == null || token.isEmpty() || !MessageDigest.isEqual(tok.getBytes(), token.getBytes())) return null;
            try {
                JSONObject a = new JSONObject(argsJson == null ? "{}" : argsJson);
                return dispatch(method, a);
            } catch (Exception e) {
                App.logError(MainActivity.this, "bridge " + method + ": " + e);
                return err(e);
            }
        }
    }

    private String dispatch(String method, final JSONObject a) throws Exception {
        final Context ctx = this;
        JSONObject o = new JSONObject();
        switch (method) {
            case "getState": { String s = store.readState(); o.put("state", s); if (s == null && store.lostState()) o.put("lost", true); return o.toString(); }
            case "saveState": store.writeState(a.getString("state")); return "{\"ok\":true}";
            case "listCourses": o.put("courses", store.list()); return o.toString();
            case "deleteCourse": o.put("ok", store.delete(a.getString("id"))); return o.toString();
            case "binCourse": o.put("ok", store.toBin(a.getString("id"), a.optString("info", "{}"))); return o.toString();
            case "listBin": o.put("items", store.listBin()); return o.toString();
            case "unbin":
                try { o.put("info", store.fromBin(a.getString("key"))); o.put("ok", true); return o.toString(); }
                catch (java.io.IOException e) { return err(e); }
            case "autoBackup": {
                final int cb = a.getInt("cb");
                final String state = a.getString("state"), name = a.getString("name");
                io.execute(new Runnable() {
                    @Override public void run() {
                        try { autoBackup(state, name); callback(cb, "{\"ok\":true}"); } catch (Exception e) { App.logError(MainActivity.this, "backup: " + e); callback(cb, err(e)); }
                    }
                });
                return "{\"pending\":true}";
            }
            case "saveDeck": store.saveDeck(a.getString("deck")); return "{\"ok\":true}";
            case "savePicture":
                store.savePicture(a.getString("id"), a.getString("name"), android.util.Base64.decode(a.getString("data"), android.util.Base64.DEFAULT));
                return "{\"ok\":true}";
            case "exportDeck": {
                final int cb = a.getInt("cb");
                pendingDeck = a.getString("id");
                final String name = a.optString("name", "deck.zip");
                ui.post(new Runnable() {
                    @Override public void run() {
                        Intent i = new Intent(Intent.ACTION_CREATE_DOCUMENT);
                        i.addCategory(Intent.CATEGORY_OPENABLE);
                        i.setType("application/zip");
                        i.putExtra(Intent.EXTRA_TITLE, name);
                        requestCb.put(REQ_DECK, cb);
                        try { startActivityForResult(i, REQ_DECK); } catch (Exception e) { requestCb.remove(REQ_DECK); callback(cb, err(e)); }
                    }
                });
                return "{\"pending\":true}";
            }
            case "importCourse": {
                final int cb = a.getInt("cb");
                ui.post(new Runnable() {
                    @Override public void run() {
                        Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT);
                        i.addCategory(Intent.CATEGORY_OPENABLE);
                        i.setType("*/*");
                        i.putExtra(Intent.EXTRA_MIME_TYPES, new String[]{"application/zip", "application/x-zip-compressed", "application/x-zip", "multipart/x-zip", "application/octet-stream"});
                        requestCb.put(REQ_COURSE, cb);
                        try { startActivityForResult(i, REQ_COURSE); } catch (Exception e) { requestCb.remove(REQ_COURSE); callback(cb, err(e)); }
                    }
                });
                return "{\"pending\":true}";
            }
            case "exportBackup": {
                final int cb = a.getInt("cb");
                pendingBackupState = a.getString("state");
                final String name = a.optString("name", "engram-backup.zip");
                ui.post(new Runnable() {
                    @Override public void run() {
                        Intent i = new Intent(Intent.ACTION_CREATE_DOCUMENT);
                        i.addCategory(Intent.CATEGORY_OPENABLE);
                        i.setType("application/zip");
                        i.putExtra(Intent.EXTRA_TITLE, name);
                        requestCb.put(REQ_EXPORT, cb);
                        try { startActivityForResult(i, REQ_EXPORT); } catch (Exception e) { requestCb.remove(REQ_EXPORT); callback(cb, err(e)); }
                    }
                });
                return "{\"pending\":true}";
            }
            case "importBackup": {
                final int cb = a.getInt("cb");
                ui.post(new Runnable() {
                    @Override public void run() {
                        Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT);
                        i.addCategory(Intent.CATEGORY_OPENABLE);
                        i.setType("*/*");
                        requestCb.put(REQ_RESTORE, cb);
                        try { startActivityForResult(i, REQ_RESTORE); } catch (Exception e) { requestCb.remove(REQ_RESTORE); callback(cb, err(e)); }
                    }
                });
                return "{\"pending\":true}";
            }
            case "haptic": {
                final String kind = a.optString("kind", "tap");
                ui.post(new Runnable() {
                    @Override public void run() {
                        if (web == null) return;
                        int c;
                        switch (kind) {
                            case "success": c = HapticFeedbackConstants.CONFIRM; break;
                            case "error": c = HapticFeedbackConstants.REJECT; break;
                            case "tick": c = HapticFeedbackConstants.CLOCK_TICK; break;
                            default: c = HapticFeedbackConstants.KEYBOARD_TAP;
                        }
                        web.performHapticFeedback(c);
                    }
                });
                return null;
            }
            case "updateWidget":
                getSharedPreferences("widget", MODE_PRIVATE).edit().putString("data", a.toString()).apply();
                ui.post(new Runnable() { @Override public void run() { WidgetProvider.updateAll(ctx); } });
                return null;
            case "diag":
                o.put("version", BuildConfig.VERSION);
                o.put("device", Build.MANUFACTURER + " " + Build.MODEL + " · Android " + Build.VERSION.RELEASE + " (API " + Build.VERSION.SDK_INT + ")");
                o.put("crash", App.readFile(new File(getFilesDir(), "crash.txt")));
                o.put("errors", App.readFile(new File(getFilesDir(), "errors.log")));
                return o.toString();
            case "clearDiag":
                new File(getFilesDir(), "crash.txt").delete();
                new File(getFilesDir(), "errors.log").delete();
                return null;
            case "logError": App.logError(this, "js: " + a.optString("msg")); return null;
            case "seedSample": {
                SharedPreferences p = getSharedPreferences("app", MODE_PRIVATE);
                boolean seeded = p.getBoolean("seeded", false);
                if (seeded && p.getInt("builtinCode", 0) == BuildConfig.CODE) { o.put("results", new org.json.JSONArray()); return o.toString(); }
                // first launch: install all; after an app update: refresh built-in courses that are still installed,
                // and install built-in courses this app has never offered before (removed ones stay removed)
                org.json.JSONArray rs = installBuiltins(seeded);
                o.put("results", rs);
                boolean all = true;
                for (int i = 0; i < rs.length(); i++) { JSONObject r = rs.getJSONObject(i); if (!r.optBoolean("ok") && !r.optBoolean("skipped")) all = false; }
                SharedPreferences.Editor e = p.edit().putBoolean("seeded", true);
                if (all) e.putInt("builtinCode", BuildConfig.CODE); // else the next start tries again
                e.apply();
                return o.toString();
            }
            case "installSample": {
                final int cb = a.getInt("cb");
                io.execute(new Runnable() {
                    @Override public void run() {
                        JSONObject r = new JSONObject();
                        try { r.put("ok", true); r.put("results", installBuiltins(false)); } catch (Exception e) { callback(cb, err(e)); return; }
                        callback(cb, r.toString());
                    }
                });
                return "{\"pending\":true}";
            }
            case "setIcon": { // switch the launcher icon by enabling one activity-alias and disabling the rest
                String want = a.optString("name", "aurora");
                String[] all = { "aurora", "ocean", "violet", "ice", "mint", "dusk" };
                boolean known = false; for (String n : all) if (n.equals(want)) known = true;
                if (!known) want = "aurora";
                android.content.pm.PackageManager pm = getPackageManager();
                for (String n : all) {
                    android.content.ComponentName cn = new android.content.ComponentName(this, getPackageName() + ".Icon" + Character.toUpperCase(n.charAt(0)) + n.substring(1));
                    pm.setComponentEnabledSetting(cn, n.equals(want) ? android.content.pm.PackageManager.COMPONENT_ENABLED_STATE_ENABLED : android.content.pm.PackageManager.COMPONENT_ENABLED_STATE_DISABLED, android.content.pm.PackageManager.DONT_KILL_APP);
                }
                o.put("ok", true); return o.toString();
            }
            case "shareText": {
                final String text = a.optString("text", ""), title = a.optString("title", "Share");
                ui.post(new Runnable() {
                    @Override public void run() {
                        Intent i = new Intent(Intent.ACTION_SEND);
                        i.setType("text/plain");
                        i.putExtra(Intent.EXTRA_TEXT, text);
                        i.putExtra(Intent.EXTRA_SUBJECT, title);
                        try { startActivity(Intent.createChooser(i, title)); } catch (Exception ignored) { }
                    }
                });
                return "{\"ok\":true}";
            }
            case "pendingIntent": {
                String r;
                synchronized (pendingImports) { r = pendingImports.isEmpty() ? null : pendingImports.remove(0); }
                if (r == null) return null;
                o.put("kind", "import"); o.put("result", new JSONObject(r));
                return o.toString();
            }
            case "speak": {
                final String text = a.optString("text", ""), lang = a.optString("lang", "");
                final float rate = (float) a.optDouble("rate", 1.0);
                ttsStart();
                if (ttsState == 1) { pendingSpeech = new String[]{text, lang, String.valueOf(rate)}; o.put("ok", true); o.put("starting", true); return o.toString(); }
                TextToSpeech t = engineFor(lang);
                if (t == null) {
                    o.put("ok", false);
                    if (othersStarting()) pendingSpeech = new String[]{text, lang, String.valueOf(rate)}; // said when the one that has it is awake
                    o.put("reason", othersStarting() ? "starting" : (ttsState == -1 && others.isEmpty()) ? "no-engine" : "no-voice");
                    return o.toString();
                }
                speakNow(t, text, lang, rate);
                o.put("ok", true);
                return o.toString();
            }
            case "ttsInfo": {
                ttsStart();
                String lang = a.optString("lang", "");
                TextToSpeech t = ttsState == 2 || !others.isEmpty() ? engineFor(lang) : null;
                o.put("ready", t != null);
                o.put("starting", ttsState == 1 || othersStarting());
                o.put("engine", t == null ? JSONObject.NULL : (t == tts ? (tts.getDefaultEngine()) : engineName(t)));
                org.json.JSONArray list = new org.json.JSONArray();
                try {
                    TextToSpeech probe = tts != null ? tts : new TextToSpeech(getApplicationContext(), null);
                    for (TextToSpeech.EngineInfo e : probe.getEngines()) list.put(new JSONObject().put("pkg", e.name).put("label", e.label));
                } catch (Exception ignored) { }
                o.put("engines", list);
                o.put("defaultEngine", tts != null && ttsState == 2 ? tts.getDefaultEngine() : JSONObject.NULL);
                return o.toString();
            }
            case "openStore": {
                final String pkg = a.optString("pkg", ""), web = a.optString("web", "");
                ui.post(new Runnable() { @Override public void run() {
                    try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=" + pkg)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); }
                    catch (Exception e) { try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(web))); } catch (Exception ignored) { } }
                } });
                return null;
            }
            case "openApp": {
                Intent li = getPackageManager().getLaunchIntentForPackage(a.optString("pkg", ""));
                if (li == null) { o.put("ok", false); return o.toString(); }
                startActivity(li); o.put("ok", true); return o.toString();
            }
            case "ttsSettings": {
                ui.post(new Runnable() { @Override public void run() {
                    try { startActivity(new Intent("com.android.settings.TTS_SETTINGS")); }
                    catch (Exception e) { try { startActivity(new Intent(android.provider.Settings.ACTION_SETTINGS)); } catch (Exception ignored) { } }
                } });
                return null;
            }
            case "ttsRefresh": {
                // a voice app was just installed or a voice downloaded: start over so new engines and voices are seen
                if (tts != null) { try { tts.shutdown(); } catch (Exception ignored) { } tts = null; }
                for (TextToSpeech x : others.values()) { try { x.shutdown(); } catch (Exception ignored) { } }
                others.clear(); otherState.clear(); ttsState = 0; lastUsed = null;
                ttsStart();
                return null;
            }
            case "reminder": {
                SharedPreferences rp = Reminder.prefs(this);
                if (a.has("on")) {
                    rp.edit().putBoolean("on", a.getBoolean("on")).putInt("hour", a.optInt("hour", 19)).putInt("minute", a.optInt("minute", 0)).apply();
                    if (a.getBoolean("on") && Build.VERSION.SDK_INT >= 33 && checkSelfPermission(android.Manifest.permission.POST_NOTIFICATIONS) != android.content.pm.PackageManager.PERMISSION_GRANTED) {
                        ui.post(new Runnable() { @Override public void run() { requestPermissions(new String[]{android.Manifest.permission.POST_NOTIFICATIONS}, 21); } });
                    }
                    Reminder.schedule(this);
                }
                o.put("on", rp.getBoolean("on", false)); o.put("hour", rp.getInt("hour", 19)); o.put("minute", rp.getInt("minute", 0));
                o.put("allowed", Build.VERSION.SDK_INT < 33 || checkSelfPermission(android.Manifest.permission.POST_NOTIFICATIONS) == android.content.pm.PackageManager.PERMISSION_GRANTED);
                return o.toString();
            }
            case "stopSpeech": pendingSpeech = null; if (tts != null) tts.stop(); for (TextToSpeech x : others.values()) { try { x.stop(); } catch (Exception ignored) { } } return null;
            case "exit": ui.post(new Runnable() { @Override public void run() { finish(); } }); return null;
        }
        throw new IllegalArgumentException("Unknown method " + method);
    }

    /* ---------------- Text-to-speech ---------------- */
    private void ttsStart() {
        if (ttsState != 0) return;
        ttsState = 1;
        tts = new TextToSpeech(getApplicationContext(), new TextToSpeech.OnInitListener() {
            @Override public void onInit(int status) {
                ttsState = status == TextToSpeech.SUCCESS ? 2 : -1;
                startOthers();
                speakPending();
            }
        });
    }
    /** Says what was asked for while the voices were waking up, as soon as one of them can. */
    private void speakPending() {
        String[] p = pendingSpeech;
        if (p == null) return;
        TextToSpeech t = engineFor(p[1]);
        if (t != null) { pendingSpeech = null; speakNow(t, p[0], p[1], Float.parseFloat(p[2])); }
        else if (ttsState != 1 && !othersStarting()) pendingSpeech = null; // none has it: the page says so
    }
    /** Start every other installed engine in the background so its languages are known. */
    private void startOthers() {
        try {
            String def = tts != null && ttsState == 2 ? tts.getDefaultEngine() : "";
            TextToSpeech probe = tts != null ? tts : null;
            if (probe == null) return;
            for (TextToSpeech.EngineInfo e : probe.getEngines()) {
                final String name = e.name;
                if (name.equals(def) || others.containsKey(name)) continue;
                otherState.put(name, 1);
                others.put(name, new TextToSpeech(getApplicationContext(), new TextToSpeech.OnInitListener() {
                    @Override public void onInit(int status) {
                        otherState.put(name, status == TextToSpeech.SUCCESS ? 2 : -1);
                        speakPending();
                    }
                }, name));
            }
        } catch (Exception ignored) { }
    }
    private boolean othersStarting() { for (Integer v : otherState.values()) if (v == 1) return true; return false; }
    private String engineName(TextToSpeech t) { for (java.util.Map.Entry<String, TextToSpeech> e : others.entrySet()) if (e.getValue() == t) return e.getKey(); return null; }
    private static Locale locale(String tag) { return tag == null || tag.isEmpty() ? Locale.getDefault() : Locale.forLanguageTag(tag); }
    /** The default engine if it has this language, else the first other installed engine that does. */
    private TextToSpeech engineFor(String lang) {
        if (tts != null && ttsState == 2 && has(tts, lang)) return tts;
        for (java.util.Map.Entry<String, TextToSpeech> e : others.entrySet())
            if (Integer.valueOf(2).equals(otherState.get(e.getKey())) && has(e.getValue(), lang)) return e.getValue();
        return null;
    }
    private static boolean has(TextToSpeech t, String lang) {
        try { return t.isLanguageAvailable(locale(lang)) >= TextToSpeech.LANG_AVAILABLE; } catch (Exception e) { return false; }
    }
    private void speakNow(TextToSpeech t, String text, String lang, float rate) {
        if (t == null) return;
        if (lastUsed != null && lastUsed != t) { try { lastUsed.stop(); } catch (Exception ignored) { } }
        lastUsed = t;
        t.setLanguage(locale(lang));
        t.setSpeechRate(rate);
        t.speak(text, TextToSpeech.QUEUE_FLUSH, null, "engram");
    }

    /** One result per course. One that can't be copied (a full phone) doesn't end the rest. */
    private org.json.JSONArray installBuiltins(boolean onlyUpdate) throws IOException {
        org.json.JSONArray out = new org.json.JSONArray();
        String[] names = getAssets().list("builtin");
        if (names == null) return out;
        SharedPreferences prefs = getSharedPreferences("app", MODE_PRIVATE);
        java.util.Set<String> offered = new java.util.HashSet<>(prefs.getStringSet("offered", new java.util.HashSet<String>()));
        if (onlyUpdate && offered.isEmpty()) offered.add("engram.calculus-first-look"); // installed by 1.x, before this list existed
        for (String n : names) {
            if (!n.endsWith(".zip")) continue;
            File tmp = new File(getCacheDir(), "builtin-" + n);
            try {
                try (InputStream in = getAssets().open("builtin/" + n); OutputStream os = new FileOutputStream(tmp)) {
                    byte[] b = new byte[65536]; int r; while ((r = in.read(b)) > 0) os.write(b, 0, r);
                }
                String id = CourseStore.peekId(tmp);
                boolean isNew = id != null && !offered.contains(id);
                JSONObject r = store.importZip(tmp, onlyUpdate && !isNew);
                out.put(r);
                if (id != null && (r.optBoolean("ok") || r.optBoolean("skipped"))) offered.add(id); // one that failed (a full phone) is tried again
            } catch (Exception e) {
                App.logError(this, "built-in " + n + ": " + e);
                JSONObject r = new JSONObject();
                try { r.put("ok", false); r.put("error", String.valueOf(e.getMessage())); } catch (org.json.JSONException ignored) { }
                out.put(r);
            } finally { tmp.delete(); }
        }
        prefs.edit().putStringSet("offered", offered).apply();
        return out;
    }
}
