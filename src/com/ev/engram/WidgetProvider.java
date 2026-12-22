package com.ev.engram;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.os.Bundle;
import android.util.TypedValue;
import android.view.View;
import android.widget.RemoteViews;

import org.json.JSONObject;

import java.time.LocalDateTime;

/** Home-screen widget: streak, today's score, reviews due, next lesson. */
public class WidgetProvider extends AppWidgetProvider {
    @Override
    public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        for (int id : ids) m.updateAppWidget(id, build(c, opts(m, id)));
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
                due = o.optInt("due", 0);
                next = o.optString("next", "");
                course = o.optString("course", "");
            }
        } catch (Exception ignored) { }
        v.setTextViewText(R.id.w_streak, String.valueOf(streak));
        v.setTextViewText(R.id.w_streak_label, streak == 1 ? "day streak" : "day streak");
        v.setImageViewResource(R.id.w_flame, activeToday ? R.drawable.w_flame : R.drawable.w_flame_cold);
        v.setTextViewText(R.id.w_score, score + " · " + tier);
        String line;
        if (due > 0) line = due + (due == 1 ? " review due" : " reviews due");
        else if (!next.isEmpty()) line = "Next: " + next;
        else line = activeToday ? "All done today" : "Tap to learn";
        v.setTextViewText(R.id.w_line, line);
        // 20dp of room on every side leaves less for the words, so a small widget drops lines from the bottom up
        // (the whole widget needs 164dp of height), then the title, then shrinks the number; a narrow one drops "day streak".
        boolean tall = hdp == 0 || hdp >= 164, mid = hdp == 0 || hdp >= 144, title = hdp == 0 || hdp >= 117;
        v.setViewVisibility(R.id.w_line, tall ? View.VISIBLE : View.GONE);
        v.setViewVisibility(R.id.w_score, mid ? View.VISIBLE : View.GONE);
        v.setViewVisibility(R.id.w_title, title ? View.VISIBLE : View.GONE);
        v.setTextViewTextSize(R.id.w_streak, TypedValue.COMPLEX_UNIT_SP, hdp == 0 || hdp >= 94 ? 37 : 26);
        int need = 32 + 21 * String.valueOf(streak).length() + 61;
        v.setViewVisibility(R.id.w_streak_label, wdp == 0 || wdp - 40 >= need ? View.VISIBLE : View.GONE);
        Intent i = new Intent(c, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        PendingIntent pi = PendingIntent.getActivity(c, 0, i, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
        v.setOnClickPendingIntent(android.R.id.background, pi);
        return v;
    }
}
