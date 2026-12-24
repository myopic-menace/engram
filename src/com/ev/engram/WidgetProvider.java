package com.ev.engram;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.os.Bundle;
import android.text.Layout;
import android.text.StaticLayout;
import android.text.TextPaint;
import android.text.TextUtils;
import android.util.DisplayMetrics;
import android.util.TypedValue;
import android.view.View;
import android.widget.RemoteViews;

import org.json.JSONObject;

import java.time.LocalDateTime;
import java.time.ZoneId;

/** Home-screen widget: streak, today's score, reviews due, next lesson. */
public class WidgetProvider extends AppWidgetProvider {
    static final String NEW_DAY = "com.ev.engram.NEW_DAY";

    @Override
    public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        for (int id : ids) m.updateAppWidget(id, build(c, opts(m, id)));
        nextDay(c);
    }

    /**
     * The widget changes when Engram hands over new numbers, and when a new day starts. For the new day, this waits until
     * the phone is awake anyway. A widget that refreshes itself every hour (updatePeriodMillis, until 2.27.1) wakes the
     * phone each time, also at night.
     */
    static void nextDay(Context c) {
        int start = 0;
        try { start = new JSONObject(c.getSharedPreferences("widget", Context.MODE_PRIVATE).getString("data", "{}")).optInt("dayStart", 0); } catch (Exception ignored) { }
        long at = ReminderTime.nextTrigger(LocalDateTime.now(), start, 0).atZone(ZoneId.systemDefault()).toInstant().toEpochMilli();
        PendingIntent pi = PendingIntent.getBroadcast(c, 9, new Intent(c, Reminder.class).setAction(NEW_DAY), PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
        ((AlarmManager) c.getSystemService(Context.ALARM_SERVICE)).setWindow(AlarmManager.RTC, at, 10 * 60000L, pi);
    }

    /** The launcher changed this widget's options (its size, or whether it draws the glass card): draw it again. */
    @Override
    public void onAppWidgetOptionsChanged(Context c, AppWidgetManager m, int id, Bundle options) {
        m.updateAppWidget(id, build(c, options));
    }

    /** Duskfall 2.1: a launcher that draws the shared glass card behind its widgets (Prism) sets "duskfall_glass". */
    static boolean glass(Bundle o) {
        if (o == null) return false;
        Object v = o.get("duskfall_glass");
        return Boolean.TRUE.equals(v) || "true".equals(v) || Integer.valueOf(1).equals(v);
    }

    static Bundle opts(AppWidgetManager m, int id) {
        try { return m.getAppWidgetOptions(id); } catch (Exception e) { return null; }
    }

    /** Builds the widget for the size and glass flag in the launcher's options (portrait: minimum width, maximum height). */
    static RemoteViews build(Context c, Bundle o) {
        int w = o == null ? 0 : o.getInt(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH, 0);
        int h = o == null ? 0 : o.getInt(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT, 0);
        return build(c, glass(o), w, h);
    }

    static void updateAll(Context c) {
        AppWidgetManager m = AppWidgetManager.getInstance(c);
        int[] ids = m.getAppWidgetIds(new ComponentName(c, WidgetProvider.class));
        if (ids == null || ids.length == 0) return;
        for (int id : ids) m.updateAppWidget(id, build(c, opts(m, id)));
        nextDay(c);
    }

    static String dayKey(int startHour, int offsetDays) {
        return LocalDateTime.now().minusHours(startHour).toLocalDate().plusDays(offsetDays).toString();
    }

    /** wdp and hdp are the widget's size in dp, or 0 when the launcher has not said. */
    static RemoteViews build(Context c, boolean glass, int wdp, int hdp) {
        RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widget);
        // with the launcher's glass card behind, the widget draws no background of its own; the 20dp of room stays
        v.setInt(android.R.id.background, "setBackgroundResource", glass ? 0 : R.drawable.w_bg);
        int streak = 0, score = 0, due = 0;
        String tier = "Idle", next = "", course = "";
        boolean activeToday = false;
        try {
            String raw = c.getSharedPreferences("widget", Context.MODE_PRIVATE).getString("data", null);
            if (raw != null) {
                JSONObject o = new JSONObject(raw);
                int start = o.optInt("dayStart", 0);
                String today = dayKey(start, 0), yesterday = dayKey(start, -1);
                String last = o.optString("lastActive", "");
                activeToday = today.equals(last);
                // aliveUntil = last day on which the streak can still be continued (rest days push it out)
                String alive = o.optString("aliveUntil", "");
                boolean ok = alive.isEmpty() ? (activeToday || yesterday.equals(last)) : today.compareTo(alive) <= 0;
                if (ok) streak = o.optInt("streak", 0);
                if (today.equals(o.optString("scoreDay"))) { score = o.optInt("score", 0); tier = o.optString("tier", "Idle"); }
                due = ReminderTime.due(o, today);
                next = o.optString("next", "");
                course = o.optString("course", "");
            }
        } catch (Exception ignored) { }
        v.setImageViewResource(R.id.w_flame, activeToday ? R.drawable.w_flame : R.drawable.w_flame_cold);
        String line;
        if (due > 0) line = due + (due == 1 ? " review due" : " reviews due");
        else if (!next.isEmpty()) line = "Next: " + next;
        else line = activeToday ? "All done today" : "Tap to learn";
        // The words are drawn here, in Jost, and handed over as pictures: a launcher builds a widget's views with a
        // restricted context, which refuses the app's own fonts, so a TextView would fall back to the phone's letters.
        // Each picture carries its words as its description, for TalkBack.
        // 20dp of room on every side leaves less for the words. They are measured, so a small widget, or a phone set to
        // larger text, first takes a smaller number (without "day streak" where it is narrow), then drops the title,
        // the score and the last line when they don't fit, instead of squeezing them.
        float d = c.getResources().getDisplayMetrics().density;
        int room = (wdp == 0 ? 240 : wdp) - 40;
        float wide = (room - 32) * d, left = hdp == 0 ? 1e6f : (hdp - 40 + 1) * d;
        String n = String.valueOf(streak);
        Bitmap row = null;
        for (float sp : new float[] { 37, 26, 19, 14 }) {
            row = streakRow(c, n, "day streak", sp);
            if (row.getWidth() > wide) row = streakRow(c, n, null, sp);
            if (row.getWidth() <= wide && row.getHeight() <= left) break;
        }
        left -= Math.max(26 * d, row.getHeight()); // the flame beside it is 26dp
        Bitmap title = oneLine(c, "ENGRAM", 12.5f, 0xFFD6F6F2, .16f, room);
        Bitmap mark = oneLine(c, score + " · " + tier, 14, 0xFFF4F6FA, 0, room);
        if (mark == null) mark = words(c, String.valueOf(score), R.font.jost_medium, 14, 0xFFF4F6FA, 0, room, 1);
        Bitmap last = words(c, line, R.font.jost_regular, 13, 0xFFAEB6CC, 0, room, 2);
        boolean top = title != null && left >= title.getHeight() + 8 * d;
        if (top) left -= title.getHeight() + 8 * d;
        boolean mid = (top || title == null) && left >= mark.getHeight() + 8 * d;
        if (mid) left -= mark.getHeight() + 8 * d;
        if (last.getHeight() + d > left) last = words(c, line, R.font.jost_regular, 13, 0xFFAEB6CC, 0, room, 1);
        boolean low = mid && left >= last.getHeight() + d;
        v.setViewVisibility(R.id.w_title, top ? View.VISIBLE : View.GONE);
        v.setViewVisibility(R.id.w_score, mid ? View.VISIBLE : View.GONE);
        v.setViewVisibility(R.id.w_line, low ? View.VISIBLE : View.GONE);
        v.setViewLayoutMargin(R.id.w_row, RemoteViews.MARGIN_TOP, top ? 8 : 0, TypedValue.COMPLEX_UNIT_DIP);
        if (title != null) words(c, v, R.id.w_title, "Engram", title);
        words(c, v, R.id.w_streak, n + " day streak", row);
        words(c, v, R.id.w_score, score + ", " + tier, mark);
        words(c, v, R.id.w_line, line, last);
        Intent i = new Intent(c, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        PendingIntent pi = PendingIntent.getActivity(c, 0, i, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
        v.setOnClickPendingIntent(android.R.id.background, pi);
        return v;
    }

    static void words(Context c, RemoteViews v, int id, String says, Bitmap b) {
        v.setImageViewBitmap(id, b);
        v.setContentDescription(id, says);
    }

    static TextPaint paint(Context c, int font, float sp, int color, float tracking) {
        TextPaint p = new TextPaint(Paint.ANTI_ALIAS_FLAG | Paint.SUBPIXEL_TEXT_FLAG);
        try { p.setTypeface(c.getResources().getFont(font)); } catch (Exception ignored) { }
        p.setTextSize(TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_SP, sp, c.getResources().getDisplayMetrics()));
        p.setColor(color);
        p.setLetterSpacing(tracking);
        p.setFontFeatureSettings("tnum");
        return p;
    }

    /** One piece of text as a picture, at the screen's own density: at most maxWdp wide and maxLines tall, cut with "…". */
    static Bitmap words(Context c, String t, int font, float sp, int color, float tracking, int maxWdp, int maxLines) {
        DisplayMetrics dm = c.getResources().getDisplayMetrics();
        TextPaint p = paint(c, font, sp, color, tracking);
        int max = Math.max(1, Math.round(maxWdp * dm.density));
        int w = Math.max(1, Math.min(max, (int) Math.ceil(Layout.getDesiredWidth(t, p)) + 1));
        StaticLayout l = StaticLayout.Builder.obtain(t, 0, t.length(), p, w).setIncludePad(false).setMaxLines(maxLines)
            .setEllipsize(TextUtils.TruncateAt.END).build();
        Bitmap b = Bitmap.createBitmap(dm, w, Math.max(1, l.getHeight()), Bitmap.Config.ARGB_8888);
        l.draw(new Canvas(b));
        return b;
    }

    /** A whole line in medium weight, a little smaller where it's narrow; null when it still doesn't fit. */
    static Bitmap oneLine(Context c, String t, float sp, int color, float tracking, int roomDp) {
        float room = roomDp * c.getResources().getDisplayMetrics().density;
        for (float s = sp; s >= sp * .75f; s -= .5f)
            if (Layout.getDesiredWidth(t, paint(c, R.font.jost_medium, s, color, tracking)) + 1 <= room) return words(c, t, R.font.jost_medium, s, color, tracking, roomDp, 1);
        return null;
    }

    /** The streak number, light, with "day streak" beside it on the same baseline (label null: the number alone). */
    static Bitmap streakRow(Context c, String n, String label, float sp) {
        DisplayMetrics dm = c.getResources().getDisplayMetrics();
        TextPaint big = paint(c, R.font.jost_light, sp, 0xFFF4F6FA, 0), small = paint(c, R.font.jost_regular, 13, 0xFFAEB6CC, 0);
        Paint.FontMetrics fm = big.getFontMetrics();
        float nw = big.measureText(n), gap = 6 * dm.density, lw = label == null ? 0 : gap + small.measureText(label);
        Bitmap b = Bitmap.createBitmap(dm, Math.max(1, (int) Math.ceil(nw + lw) + 1), Math.max(1, (int) Math.ceil(fm.descent - fm.ascent)), Bitmap.Config.ARGB_8888);
        Canvas cv = new Canvas(b);
        cv.drawText(n, 0, -fm.ascent, big);
        if (label != null) cv.drawText(label, nw + gap, -fm.ascent, small);
        return b;
    }
}
