package com.ev.engram;

import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.security.SecureRandom;
import java.util.*;
import java.util.regex.Pattern;
import java.util.zip.*;

/** Course install/storage. Plain Java (no Android imports) so it can be unit tested on the JVM. */
public final class CourseStore {
    public static final Pattern ID_RE = Pattern.compile("^[a-z0-9][a-z0-9._-]{1,79}$");
    static final long MAX_TOTAL = 500L * 1024 * 1024, MAX_ENTRY = 200L * 1024 * 1024;
    static final int MAX_ENTRIES = 20000;
    private final File root, courses;
    private final SecureRandom rnd = new SecureRandom();

    public CourseStore(File root) {
        this.root = root;
        this.courses = new File(root, "courses");
        recover();
        courses.mkdirs();
        sweepDecks();
        sweepBin(System.currentTimeMillis());
    }

    /** Cleans up after an import or restore that was interrupted (app killed mid-way). */
    private void recover() {
        File[] rs = root.listFiles();
        if (rs != null) for (File f : rs) {
            String n = f.getName();
            if (n.startsWith(".restore-")) deleteTree(f);
            else if (n.startsWith(".oldcourses-")) { if (!courses.exists()) f.renameTo(courses); else deleteTree(f); }
        }
        File[] cs = courses.listFiles();
        if (cs != null) for (File f : cs) {
            String n = f.getName();
            if (n.startsWith(".tmp-")) deleteTree(f);
            else if (n.startsWith(".old-")) {
                String id = "";
                try { id = new JSONObject(new String(readAll(new FileInputStream(new File(f, "course.json"))), StandardCharsets.UTF_8)).optString("id", ""); } catch (Exception ignored) { }
                if (ID_RE.matcher(id).matches() && !new File(courses, id).exists()) f.renameTo(new File(courses, id));
                else deleteTree(f);
            }
        }
    }

    public File coursesDir() { return courses; }

    /* ---------------- State ---------------- */
    public synchronized String readState() {
        File cur = new File(root, "state.json"), bak = new File(root, "state.bak");
        String s = readValid(cur);
        if (s != null) return s;
        // state.json is missing or damaged: fall back to the previous save, and keep the damaged file for diagnosis
        if (cur.exists()) cur.renameTo(new File(root, "state.corrupt-" + System.currentTimeMillis()));
        return readValid(bak);
    }

    /** True when there was progress here once and none of it can be read (not on a first start). */
    public synchronized boolean lostState() {
        String[] names = root.list();
        if (readValid(new File(root, "state.json")) != null || readValid(new File(root, "state.bak")) != null || names == null) return false;
        for (String n : names) if (n.equals("state.bak") || n.startsWith("state.corrupt-")) return true;
        return false;
    }

    private static String readValid(File f) {
        if (!f.isFile()) return null;
        try {
            String s = new String(readAll(new FileInputStream(f)), StandardCharsets.UTF_8);
            new JSONObject(s);
            return s;
        } catch (Exception e) { return null; }
    }

    public synchronized void writeState(String json) throws IOException {
        File tmp = new File(root, "state.tmp"), cur = new File(root, "state.json"), bak = new File(root, "state.bak");
        try (FileOutputStream o = new FileOutputStream(tmp)) { o.write(json.getBytes(StandardCharsets.UTF_8)); o.getFD().sync(); }
        if (cur.exists()) { bak.delete(); cur.renameTo(bak); }
        if (!tmp.renameTo(cur)) throw new IOException("Could not save progress");
    }

    /* ---------------- Courses ---------------- */
    public JSONArray list() {
        JSONArray out = new JSONArray();
        File[] dirs = courses.listFiles();
        if (dirs == null) return out;
        Arrays.sort(dirs);
        for (File d : dirs) {
            if (!d.isDirectory() || d.getName().startsWith(".")) continue;
            File m = new File(d, "course.json");
            if (!m.isFile()) continue;
            try {
                JSONObject o = new JSONObject();
                o.put("manifest", new JSONObject(new String(readAll(new FileInputStream(m)), StandardCharsets.UTF_8)));
                out.put(o);
            } catch (Exception ignored) { }
        }
        return out;
    }

    public boolean delete(String id) {
        if (!ID_RE.matcher(id).matches()) return false;
        File d = new File(courses, id);
        return d.exists() && deleteTree(d);
    }

    /* ---------------- Bin: removed courses and decks wait here for 30 days ---------------- */
    static final long BIN_KEEP = 30L * 24 * 3600 * 1000;

    /** Moves a course to the bin. info: whatever the app needs to bring its progress back (JSON, kept as it is). */
    public synchronized boolean toBin(String id, String info) throws IOException {
        if (id == null || !ID_RE.matcher(id).matches()) return false;
        File d = new File(courses, id);
        return d.isDirectory() && binDir(d, info);
    }

    private boolean binDir(File d, String info) throws IOException {
        File bin = new File(root, "bin");
        bin.mkdirs();
        long at = System.currentTimeMillis();
        File to = new File(bin, at + "_" + d.getName());
        while (to.exists()) to = new File(bin, (++at) + "_" + d.getName());
        writeFile(new File(d, ".bin-info.json"), (info == null ? "{}" : info).getBytes(StandardCharsets.UTF_8));
        return d.renameTo(to);
    }

    /** What is in the bin, newest first: key, id, title, deck, cards, at. */
    public JSONArray listBin() {
        java.util.TreeMap<String, JSONObject> out = new java.util.TreeMap<>(Collections.reverseOrder());
        File[] fs = new File(root, "bin").listFiles();
        if (fs != null) for (File f : fs) {
            try {
                int u = f.getName().indexOf('_');
                JSONObject m = new JSONObject(new String(readAll(new FileInputStream(new File(f, "course.json"))), StandardCharsets.UTF_8)), o = new JSONObject();
                o.put("key", f.getName()).put("id", f.getName().substring(u + 1)).put("at", Long.parseLong(f.getName().substring(0, u)));
                o.put("title", m.optString("title")).put("deck", m.optBoolean("deck")).put("cards", m.optJSONArray("cards") == null ? 0 : m.optJSONArray("cards").length());
                out.put(f.getName(), o);
            } catch (Exception ignored) { }
        }
        return new JSONArray(out.values());
    }

    /** Puts a course back and returns the info saved with it. */
    public synchronized String fromBin(String key) throws IOException {
        if (key == null || !key.matches("[0-9]+_[a-z0-9][a-z0-9._-]{1,79}")) throw new UserError("That isn't in the bin any more.");
        File f = new File(new File(root, "bin"), key), dest = new File(courses, key.substring(key.indexOf('_') + 1)), info = new File(f, ".bin-info.json");
        if (!f.isDirectory()) throw new UserError("That isn't in the bin any more.");
        if (dest.exists()) throw new UserError("You have a newer copy in your Library. Remove that one first.");
        String s = info.isFile() ? new String(readAll(new FileInputStream(info)), StandardCharsets.UTF_8) : "{}";
        if (!f.renameTo(dest)) throw new IOException("Could not put it back.");
        new File(dest, ".bin-info.json").delete();
        return s;
    }

    public void sweepBin(long now) {
        File[] fs = new File(root, "bin").listFiles();
        if (fs != null) for (File f : fs) {
            try { if (now - Long.parseLong(f.getName().substring(0, f.getName().indexOf('_'))) > BIN_KEEP) deleteTree(f); } catch (RuntimeException ignored) { }
        }
    }

    /** Which automatic backups to delete. Kept: the newest three, the newest of each of the two months before, and the biggest one,
        so a day when something went missing can never push out the last good copy. names look like engram-auto-2026-12-22.zip. */
    public static java.util.List<Integer> oldBackups(final java.util.List<String> names, java.util.List<Long> sizes) {
        java.util.List<Integer> order = new java.util.ArrayList<>(), drop = new java.util.ArrayList<>();
        for (int i = 0; i < names.size(); i++) order.add(i);
        Collections.sort(order, new java.util.Comparator<Integer>() { @Override public int compare(Integer a, Integer b) { return names.get(b).compareTo(names.get(a)); } });
        int biggest = -1;
        for (int i : order) if (biggest < 0 || sizes.get(i) > sizes.get(biggest)) biggest = i;
        java.util.Set<String> months = new java.util.LinkedHashSet<>();
        for (int n = 0; n < order.size(); n++) {
            int i = order.get(n);
            String name = names.get(i), month = name.length() >= 19 ? name.substring(12, 19) : name;
            boolean first = months.add(month);
            if (n < 3 || i == biggest || (first && months.size() <= 3)) continue;
            drop.add(i);
        }
        return drop;
    }

    /** Returns the file for a course-relative path, or null if it is outside the course or missing. */
    public File resolve(String id, String path) {
        if (id == null || !ID_RE.matcher(id).matches() || path == null) return null;
        File base = new File(courses, id);
        try {
            File f = new File(base, path).getCanonicalFile();
            String b = base.getCanonicalPath() + File.separator;
            if (!f.getPath().startsWith(b) || !f.isFile()) return null;
            return f;
        } catch (IOException e) { return null; }
    }

    /** Install a course zip. Never throws; returns {ok:false,error} on any problem. */
    public JSONObject importZip(File zipFile) { return importZip(zipFile, false); }

    /** @param onlyUpdate install only if this course is already installed with a different version (used for built-in courses). */
    public JSONObject importZip(File zipFile, boolean onlyUpdate) {
        JSONObject res = new JSONObject();
        File tmp = null;
        try {
            try (ZipFile z = new ZipFile(zipFile)) {
                List<? extends ZipEntry> entries = Collections.list(z.entries());
                if (entries.size() > MAX_ENTRIES) throw new UserError("The zip has too many files.");
                String prefix = findPrefix(z, entries);
                ZipEntry mfe = z.getEntry(prefix + "course.json");
                JSONObject m;
                try { m = new JSONObject(new String(readAll(z.getInputStream(mfe)), StandardCharsets.UTF_8)); }
                catch (JSONException e) { throw new UserError("course.json is not valid JSON: " + e.getMessage()); }
                if (m.optInt("format", 0) != 1) throw new UserError("course.json must have \"format\": 1.");
                String id = m.optString("id", "");
                if (!ID_RE.matcher(id).matches()) throw new UserError("course.json \"id\" must be lowercase letters, digits, dots or dashes.");
                if (m.optString("title", "").trim().isEmpty()) throw new UserError("course.json needs a \"title\".");
                JSONArray units = m.optJSONArray("units");
                boolean deck = m.optBoolean("deck", false);
                if (deck) tidyDeck(m);
                else if (units == null || units.length() == 0) throw new UserError("course.json needs at least one unit.");
                if (onlyUpdate) {
                    File cur = new File(new File(courses, id), "course.json");
                    String have = null;
                    if (cur.isFile()) try { have = new JSONObject(new String(readAll(new FileInputStream(cur)), StandardCharsets.UTF_8)).optString("version", ""); } catch (Exception ignored) { have = "?"; }
                    if (have == null || have.equals(m.optString("version", ""))) { res.put("ok", false); res.put("skipped", true); return res; }
                }

                tmp = new File(courses, ".tmp-" + Long.toHexString(rnd.nextLong()));
                tmp.mkdirs();
                String tmpCanon = tmp.getCanonicalPath() + File.separator;
                long total = 0;
                byte[] buf = new byte[65536];
                for (ZipEntry e : entries) {
                    String name = e.getName().replace('\\', '/');
                    if (!name.startsWith(prefix) || skip(name)) continue;
                    String rel = name.substring(prefix.length());
                    if (rel.isEmpty()) continue;
                    File out = new File(tmp, rel);
                    if (!out.getCanonicalPath().startsWith(tmpCanon)) throw new UserError("Unsafe file path in zip: " + name);
                    if (e.isDirectory()) { out.mkdirs(); continue; }
                    out.getParentFile().mkdirs();
                    long n = 0;
                    try (InputStream in = z.getInputStream(e); OutputStream o = new BufferedOutputStream(new FileOutputStream(out))) {
                        int r;
                        while ((r = in.read(buf)) > 0) {
                            n += r; total += r;
                            if (n > MAX_ENTRY || total > MAX_TOTAL) throw new UserError("The course is too large.");
                            o.write(buf, 0, r);
                        }
                    }
                }
                String prevVersion = null;
                boolean replaced;
                synchronized (this) { // never in the middle of a card being saved
                    File dest = new File(courses, id);
                    if (deck) {
                        if (dest.exists()) keepOwnCards(dest, m, tmp);
                        writeFile(new File(tmp, "course.json"), m.toString().getBytes(StandardCharsets.UTF_8));
                    }
                    replaced = dest.exists();
                    if (replaced) {
                        try {
                            JSONObject old = new JSONObject(new String(readAll(new FileInputStream(new File(dest, "course.json"))), StandardCharsets.UTF_8));
                            prevVersion = old.optString("version", null);
                        } catch (Exception ignored) { }
                        File old = new File(courses, ".old-" + Long.toHexString(rnd.nextLong()));
                        if (!dest.renameTo(old)) throw new IOException("Could not replace the old version.");
                        if (!tmp.renameTo(dest)) { old.renameTo(dest); throw new IOException("Could not install the course."); }
                        deleteTree(old);
                    } else if (!tmp.renameTo(dest)) throw new IOException("Could not install the course.");
                }
                tmp = null;
                res.put("ok", true);
                res.put("id", id);
                res.put("title", m.optString("title"));
                res.put("version", m.optString("version", ""));
                res.put("replaced", replaced);
                if (prevVersion != null) res.put("prevVersion", prevVersion);
            }
        } catch (UserError e) {
            fail(res, e.getMessage());
        } catch (ZipException e) {
            fail(res, "That file isn't a valid zip.");
        } catch (Exception e) {
            fail(res, "Import failed: " + why(e));
        } finally {
            if (tmp != null) deleteTree(tmp);
        }
        return res;
    }

    /* ---------------- Flashcard decks ----------------
       A deck is a course folder with "deck": true, cards and no lessons, so reviews, backups and restore treat it like any course. */
    static final Pattern PIC_RE = Pattern.compile("^[A-Za-z0-9][A-Za-z0-9._-]{0,99}\\.(webp|png|jpe?g|gif)$");
    static final int MAX_PICTURE = 12 * 1024 * 1024;

    private static JSONObject readManifest(File dir) throws IOException, JSONException {
        return new JSONObject(new String(readAll(new FileInputStream(new File(dir, "course.json"))), StandardCharsets.UTF_8));
    }

    private static void writeFile(File f, byte[] data) throws IOException {
        File tmp = new File(f.getParentFile(), "." + f.getName() + ".tmp");
        try (FileOutputStream o = new FileOutputStream(tmp)) { o.write(data); o.getFD().sync(); }
        if (!tmp.renameTo(f)) { tmp.delete(); throw new IOException("Could not save " + f.getName()); }
    }

    private boolean isDeck(File dir) {
        try { return readManifest(dir).optBoolean("deck", false); } catch (Exception e) { return false; }
    }

    /** Creates a deck or saves its title and cards. Never touches a folder that holds a real course. */
    public synchronized void saveDeck(String json) throws IOException, JSONException {
        JSONObject m = new JSONObject(json);
        String id = m.optString("id", "");
        if (!ID_RE.matcher(id).matches() || !m.optBoolean("deck", false)) throw new UserError("That isn't a deck.");
        File d = new File(courses, id);
        if (d.exists() && !isDeck(d)) throw new UserError("A course already uses that name.");
        d.mkdirs();
        writeFile(new File(d, "course.json"), json.getBytes(StandardCharsets.UTF_8));
    }

    public synchronized void savePicture(String id, String name, byte[] data) throws IOException {
        if (!ID_RE.matcher(id).matches() || !PIC_RE.matcher(name).matches()) throw new UserError("That picture can't be saved.");
        File d = new File(courses, id);
        if (!isDeck(d)) throw new UserError("That deck is gone.");
        if (data.length == 0 || data.length > MAX_PICTURE) throw new UserError("That picture is too large.");
        File img = new File(d, "img");
        img.mkdirs();
        writeFile(new File(img, name), data);
    }

    /** One deck as a zip that another phone can import. */
    public void exportDeck(String id, OutputStream os) throws IOException {
        File d = new File(courses, id);
        if (!ID_RE.matcher(id).matches() || !isDeck(d)) throw new UserError("That deck is gone.");
        try (ZipOutputStream z = new ZipOutputStream(new BufferedOutputStream(os))) { addTree(z, d, ""); }
    }

    /** Pictures no card uses any more. Only done at start-up, so Undo can always bring a deleted card back whole. */
    private void sweepDecks() {
        File[] ds = courses.listFiles();
        if (ds != null) for (File d : ds) {
            File[] pics = new File(d, "img").listFiles();
            if (pics == null || pics.length == 0) continue;
            try {
                JSONObject m = readManifest(d);
                if (!m.optBoolean("deck", false)) continue;
                Set<String> used = new HashSet<>();
                used.add(m.optString("icon"));
                JSONArray cs = m.optJSONArray("cards");
                if (cs == null) continue;
                for (int i = 0; i < cs.length(); i++) used.add(cs.getJSONObject(i).optString("img"));
                for (File p : pics) if (!used.contains("img/" + p.getName())) p.delete();
            } catch (Exception ignored) { }
        }
    }

    /** Fills in what a hand-made deck file may leave out: units, and a steady id for every card. */
    static void tidyDeck(JSONObject m) throws IOException, JSONException {
        m.put("units", new JSONArray());
        JSONArray cs = m.optJSONArray("cards");
        if (cs == null) throw new UserError("This deck has no cards.");
        Set<String> seen = new HashSet<>();
        for (int i = 0; i < cs.length(); i++) {
            JSONObject c = cs.optJSONObject(i);
            if (c == null) throw new UserError("Card " + (i + 1) + " in this deck isn't readable.");
            String id = c.optString("id", "").replace("|", "-").trim();
            if (id.isEmpty()) id = (c.optString("front", "").trim().isEmpty() ? c.optString("img", "") : c.optString("front")).toLowerCase(Locale.ROOT).replaceAll("[^\\p{L}\\p{N}]+", "-").replaceAll("^-|-$", "");
            if (id.isEmpty()) id = "card";
            String base = id;
            for (int n = 2; !seen.add(id); n++) id = base + "-" + n;
            c.put("id", id);
        }
    }

    /** Importing a newer copy of a deck adds to it: cards that only exist on this phone stay, with their pictures, and so do its test date
        and what it shows first. A deck that came with the app also keeps its name, the cards changed here, and stays without the ones deleted here. */
    private void keepOwnCards(File old, JSONObject m, File tmp) throws IOException {
        try {
            JSONObject o = readManifest(old);
            JSONArray mine = o.optJSONArray("cards"), cs = m.getJSONArray("cards");
            if (!o.optBoolean("deck", false) || mine == null) return;
            for (String k : new String[]{"test", "ask"}) if (!m.has(k) && o.has(k)) m.put(k, o.get(k));
            if (m.optBoolean("starter", false)) {
                m.put("title", o.optString("title", m.getString("title")));
                Set<String> drop = new HashSet<>();
                JSONArray gone = o.optJSONArray("gone");
                if (gone != null) { m.put("gone", gone); for (int i = 0; i < gone.length(); i++) drop.add(gone.getString(i)); }
                for (int i = 0; i < mine.length(); i++) if (mine.getJSONObject(i).optBoolean("mine", false)) drop.add(mine.getJSONObject(i).optString("id"));
                JSONArray left = new JSONArray();
                for (int i = 0; i < cs.length(); i++) if (!drop.contains(cs.getJSONObject(i).getString("id"))) left.put(cs.getJSONObject(i));
                m.put("cards", cs = left);
            }
            Set<String> have = new HashSet<>();
            for (int i = 0; i < cs.length(); i++) have.add(cs.getJSONObject(i).getString("id"));
            Map<String, String> moved = new HashMap<>();
            for (int i = 0; i < mine.length(); i++) {
                JSONObject c = mine.getJSONObject(i);
                if (have.contains(c.optString("id"))) continue;
                String img = c.optString("img", "");
                if (img.startsWith("img/") && PIC_RE.matcher(img.substring(4)).matches()) {
                    File from = new File(old, img);
                    String name = moved.get(img); // several cards can share a picture (one per label on it)
                    if (name == null && from.isFile()) {
                        byte[] pic = readAll(new FileInputStream(from));
                        name = img.substring(4);
                        for (int n = 2; new File(tmp, "img/" + name).exists() && !Arrays.equals(pic, readAll(new FileInputStream(new File(tmp, "img/" + name)))); n++) name = n + "-" + img.substring(4);
                        if (!new File(tmp, "img/" + name).exists()) { new File(tmp, "img").mkdirs(); writeFile(new File(tmp, "img/" + name), pic); }
                        moved.put(img, name);
                    }
                    if (name != null) c.put("img", "img/" + name);
                }
                cs.put(c);
            }
        } catch (JSONException e) { throw new IOException("the deck already here can't be read"); }
    }

    /** The course id inside a zip, or null. */
    public static String peekId(File zipFile) {
        try (ZipFile z = new ZipFile(zipFile)) {
            ZipEntry e = z.getEntry("course.json");
            if (e == null) return null;
            return new JSONObject(new String(readAll(z.getInputStream(e)), StandardCharsets.UTF_8)).optString("id", null);
        } catch (Exception ex) { return null; }
    }

    private static boolean skip(String name) {
        return name.startsWith("__MACOSX/") || name.contains("/__MACOSX/") || name.endsWith(".DS_Store") || name.endsWith("Thumbs.db");
    }

    private static String findPrefix(ZipFile z, List<? extends ZipEntry> entries) throws UserError {
        if (z.getEntry("engram-backup.json") != null) throw new UserError("This is an Engram backup, not a course. Restore it from Settings → Restore backup.");
        if (z.getEntry("course.json") != null) return "";
        Set<String> tops = new HashSet<>();
        for (ZipEntry e : entries) {
            String n = e.getName().replace('\\', '/');
            if (skip(n)) continue;
            int i = n.indexOf('/');
            tops.add(i < 0 ? "" : n.substring(0, i + 1));
        }
        if (tops.size() == 1) {
            String p = tops.iterator().next();
            if (!p.isEmpty() && z.getEntry(p + "course.json") != null) return p;
        }
        for (ZipEntry e : entries) {
            String n = e.getName().replace('\\', '/');
            if (n.endsWith("/course.json") && !skip(n) && n.indexOf('/') == n.length() - "/course.json".length())
                return n.substring(0, n.length() - "course.json".length());
        }
        throw new UserError("No course.json found. Put course.json at the top level of the zip.");
    }

    /* ---------------- Backup ---------------- */
    public void exportBackup(String stateJson, OutputStream os) throws IOException {
        try (ZipOutputStream z = new ZipOutputStream(new BufferedOutputStream(os))) {
            z.putNextEntry(new ZipEntry("engram-backup.json"));
            z.write(("{\"format\":1,\"app\":\"engram\",\"created\":" + System.currentTimeMillis() + "}").getBytes(StandardCharsets.UTF_8));
            z.closeEntry();
            z.putNextEntry(new ZipEntry("state.json"));
            z.write(stateJson.getBytes(StandardCharsets.UTF_8));
            z.closeEntry();
            addTree(z, courses, "courses/");
        }
    }

    private void addTree(ZipOutputStream z, File dir, String prefix) throws IOException {
        File[] fs = dir.listFiles();
        if (fs == null) return;
        byte[] buf = new byte[65536];
        for (File f : fs) {
            if (f.getName().startsWith(".")) continue;
            if (f.isDirectory()) { addTree(z, f, prefix + f.getName() + "/"); continue; }
            z.putNextEntry(new ZipEntry(prefix + f.getName()));
            try (InputStream in = new FileInputStream(f)) { int r; while ((r = in.read(buf)) > 0) z.write(buf, 0, r); }
            z.closeEntry();
        }
    }

    /** Restores a backup zip: replaces all courses, returns the saved state JSON. */
    public String importBackup(File zipFile) throws IOException {
        File stage = new File(root, ".restore-" + Long.toHexString(rnd.nextLong()));
        try (ZipFile z = new ZipFile(zipFile)) {
            if (z.getEntry("engram-backup.json") == null || z.getEntry("state.json") == null)
                throw new UserError("That file isn't an Engram backup.");
            String state = new String(readAll(z.getInputStream(z.getEntry("state.json"))), StandardCharsets.UTF_8);
            try { new JSONObject(state); } catch (JSONException e) { throw new UserError("The backup's progress file is damaged."); }
            stage.mkdirs();
            String canon = stage.getCanonicalPath() + File.separator;
            byte[] buf = new byte[65536];
            long total = 0;
            for (ZipEntry e : Collections.list(z.entries())) {
                String n = e.getName().replace('\\', '/');
                if (!n.startsWith("courses/") || e.isDirectory()) continue;
                File out = new File(stage, n.substring("courses/".length()));
                if (!out.getCanonicalPath().startsWith(canon)) throw new UserError("Unsafe path in backup.");
                out.getParentFile().mkdirs();
                try (InputStream in = z.getInputStream(e); OutputStream o = new FileOutputStream(out)) {
                    int r; while ((r = in.read(buf)) > 0) { total += r; if (total > MAX_TOTAL * 4) throw new UserError("Backup too large."); o.write(buf, 0, r); }
                }
            }
            File old = new File(root, ".oldcourses-" + Long.toHexString(rnd.nextLong()));
            if (courses.exists() && !courses.renameTo(old)) throw new IOException("Could not replace courses.");
            if (!stage.renameTo(courses)) { old.renameTo(courses); throw new IOException("Could not restore courses."); }
            try { writeState(state); } // courses and progress change together, or not at all
            catch (IOException e) { if (courses.renameTo(stage)) old.renameTo(courses); throw e; }
            File[] had = old.listFiles(); // courses the backup doesn't have go to the bin, not away
            if (had != null) for (File f : had) if (f.isDirectory() && ID_RE.matcher(f.getName()).matches() && !new File(courses, f.getName()).exists())
                try { binDir(f, null); } catch (IOException ignored) { } // the restore itself is done
            deleteTree(old);
            return state;
        } finally {
            if (stage.exists()) deleteTree(stage);
            courses.mkdirs();
        }
    }

    /* ---------------- Utils ---------------- */
    static boolean full(Throwable e) { return String.valueOf(e).contains("ENOSPC") || String.valueOf(e).contains("No space left"); }
    /** What went wrong, in words for a person. */
    static String why(Throwable e) { return full(e) ? "this device is full. Free up some space and try again." : e.getMessage() != null ? e.getMessage() : e.toString(); }

    public static byte[] readAll(InputStream in) throws IOException {
        try (InputStream i = in) {
            ByteArrayOutputStream bo = new ByteArrayOutputStream();
            byte[] b = new byte[16384]; int r;
            while ((r = i.read(b)) > 0) bo.write(b, 0, r);
            return bo.toByteArray();
        }
    }

    public static boolean deleteTree(File f) {
        File[] kids = f.listFiles();
        if (kids != null) for (File k : kids) deleteTree(k);
        return f.delete();
    }

    private static void fail(JSONObject res, String msg) {
        try { res.put("ok", false); res.put("error", msg); } catch (JSONException ignored) { }
    }

    public static final class UserError extends IOException {
        public UserError(String m) { super(m); }
    }
}
