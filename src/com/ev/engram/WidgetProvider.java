package com.ev.engram;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.widget.RemoteViews;

import org.json.JSONObject;

import java.time.LocalDateTime;

/** Home-screen widget: streak, today's score, reviews due, next lesson. */
public class WidgetProvider extends AppWidgetProvider {
    @Override
    public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        for (int id : ids) m.updateAppWidget(id, build(c));
    }

    static void updateAll(Context c) {
        AppWidgetManager m = AppWidgetManager.getInstance(c);
        int[] ids = m.getAppWidgetIds(new ComponentName(c, WidgetProvider.class));
        if (ids == null || ids.length == 0) return;
        RemoteViews v = build(c);
        for (int id : ids) m.updateAppWidget(id, v);
    }

    static String dayKey(int startHour, int offsetDays) {
        return LocalDateTime.now().minusHours(startHour).toLocalDate().plusDays(offsetDays).toString();
    }

    static RemoteViews build(Context c) {
        RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widget);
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
        Intent i = new Intent(c, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        PendingIntent pi = PendingIntent.getActivity(c, 0, i, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
        v.setOnClickPendingIntent(android.R.id.background, pi);
        return v;
    }
}
