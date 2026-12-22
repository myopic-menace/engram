package com.ev.engram;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.os.Looper;
import android.view.ContextThemeWrapper;
import android.view.View;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import android.widget.RemoteViews;
import android.widget.TextView;

import org.junit.Test;
import org.junit.runner.RunWith;
import org.robolectric.RobolectricTestRunner;
import org.robolectric.RuntimeEnvironment;
import org.robolectric.Shadows;
import org.robolectric.annotation.Config;
import org.robolectric.annotation.GraphicsMode;

import java.io.File;
import java.io.FileOutputStream;
import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;

/* Run by tools/widget-shots/shots.sh. Draws the real streak widget (WidgetProvider.build and res/layout/widget.xml)
   to PNGs for each fixture and size, the picker preview (widget_preview.xml), and tree.txt (each view's text, size
   and whether it takes a tap) so two versions can be compared. In a fixture, __TODAY__ and __YESTERDAY__ stand for
   Engram's current day and the day before. */
@RunWith(RobolectricTestRunner.class)
@Config(sdk = 36, application = android.app.Application.class, qualifiers = "w411dp-h891dp-xxhdpi")
@GraphicsMode(GraphicsMode.Mode.NATIVE)
public class Shots {
    // 2 × 2 on a Pixel is about 180 × 190 dp; the declared minimum is 110 × 110 and it resizes down to 110 × 80.
    static final String[] SIZES = { "180x190", "110x110", "270x110", "180x80" };

    @Test
    public void shoot() throws Exception {
        Context app = RuntimeEnvironment.getApplication();
        File out = new File(System.getProperty("shots.out")); out.mkdirs();
        File[] fx = new File(System.getProperty("shots.fixtures")).listFiles();
        java.util.Arrays.sort(fx);
        PrintWriter dump = new PrintWriter(new File(out, "tree.txt"), "UTF-8");
        String today = WidgetProvider.dayKey(0, 0), yesterday = WidgetProvider.dayKey(0, -1);
        for (File f : fx) {
            if (!f.getName().endsWith(".json")) continue;
            String name = f.getName().replace(".json", "");
            String raw = new String(Files.readAllBytes(f.toPath()), StandardCharsets.UTF_8).replace("__TODAY__", today).replace("__YESTERDAY__", yesterday);
            app.getSharedPreferences("widget", Context.MODE_PRIVATE).edit().putString("data", raw).commit();
            // SIZES.length is the first size again, as a launcher that draws the glass card itself gets it (no background)
            for (int i = 0; i <= SIZES.length; i++) {
                boolean glass = i == SIZES.length;
                String sz = SIZES[glass ? 0 : i];
                RemoteViews rv = WidgetProvider.build(app, glass, Integer.parseInt(sz.split("x")[0]), Integer.parseInt(sz.split("x")[1]));
                // A launcher gets the views through a parcel, so send them through one here too.
                android.os.Parcel pc = android.os.Parcel.obtain();
                rv.writeToParcel(pc, 0); pc.setDataPosition(0);
                rv = RemoteViews.CREATOR.createFromParcel(pc); pc.recycle();
                View v = draw(app, rv, SIZES[glass ? 0 : i], new File(out, name + (glass ? "-glass-" : "-") + SIZES[glass ? 0 : i] + ".png"));
                if (i == 0) { dump.println("## " + name); tree(v, dump, ""); }
            }
        }
        // The add-widget picker preview is a picture of the widget itself: res/drawable-nodpi/widget_preview.png is
        // preview-180x190.png (the "active" fixture with the sample numbers) scaled to 2 px per dp.
        Files.copy(new File(out, "active-180x190.png").toPath(), new File(out, "preview-180x190.png").toPath(), java.nio.file.StandardCopyOption.REPLACE_EXISTING);
        dump.close();
    }

    static View draw(Context app, RemoteViews rv, String size, File to) throws Exception {
        int wdp = Integer.parseInt(size.split("x")[0]), hdp = Integer.parseInt(size.split("x")[1]);
        // A launcher inflates another app's widget with a restricted context, which refuses the app's own fonts
        // (res/font). Draw the same way, or a missing font would not show here.
        Context c = new ContextThemeWrapper(app.createPackageContext(app.getPackageName(), Context.CONTEXT_RESTRICTED), android.R.style.Theme_DeviceDefault);
        float d = c.getResources().getDisplayMetrics().density;
        FrameLayout parent = new FrameLayout(c);
        View v = rv.apply(c, parent);
        parent.addView(v);
        Shadows.shadowOf(Looper.getMainLooper()).idle();
        int w = Math.round(wdp * d), h = Math.round(hdp * d);
        for (int k = 0; k < 2; k++) {
            parent.measure(View.MeasureSpec.makeMeasureSpec(w, View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec(h, View.MeasureSpec.EXACTLY));
            parent.layout(0, 0, w, h);
            Shadows.shadowOf(Looper.getMainLooper()).idle();
        }
        Bitmap b = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888);
        parent.draw(new Canvas(b));
        try (FileOutputStream o = new FileOutputStream(to)) { b.compress(Bitmap.CompressFormat.PNG, 100, o); }
        return v;
    }

    static void tree(View v, PrintWriter p, String ind) {
        float d = v.getResources().getDisplayMetrics().density;
        String id = v.getId() > 0 ? safeName(v) : "";
        String t = v instanceof TextView ? " \"" + ((TextView) v).getText() + "\" " + Math.round(((TextView) v).getTextSize() / d) + "dp" + (((TextView) v).getLayout() != null && ((TextView) v).getLayout().getEllipsisCount(Math.max(0, ((TextView) v).getLineCount() - 1)) > 0 ? " ELLIPSIZED" : "") : "";
        if (t.isEmpty() && v.getContentDescription() != null) t = " says \"" + v.getContentDescription() + "\"";
        p.println(ind + v.getClass().getSimpleName() + (id.isEmpty() ? "" : " #" + id) + " " + Math.round(v.getWidth() / d) + "x" + Math.round(v.getHeight() / d) + "dp" + t + (v.hasOnClickListeners() ? " TAP" : ""));
        if (v instanceof ViewGroup) for (int i = 0; i < ((ViewGroup) v).getChildCount(); i++) tree(((ViewGroup) v).getChildAt(i), p, ind + "  ");
    }
    static String safeName(View v) { try { return v.getResources().getResourceEntryName(v.getId()); } catch (Exception e) { return String.valueOf(v.getId()); } }
}
