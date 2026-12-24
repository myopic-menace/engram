package com.ev.engram;

import android.app.AlarmManager;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;

import org.json.JSONObject;

import java.time.LocalDateTime;
import java.time.ZoneId;

/** Daily reminder: one notification at the chosen time, skipped if he has already studied today or it's a rest day. */
public class Reminder extends BroadcastReceiver {
    static final String ACTION = "com.ev.engram.REMIND";
    static final String CHANNEL = "reminders";

    @Override
    public void onReceive(Context c, Intent i) {
        String a = i.getAction();
        if (WidgetProvider.NEW_DAY.equals(a)) { WidgetProvider.updateAll(c); return; }
        if (ACTION.equals(a)) notifyIfNeeded(c);
        else WidgetProvider.updateAll(c); // after boot or an update, and in another time zone, where it can be another day
        schedule(c); // after boot, after an update, and after each reminder: line up the next one
    }

    static SharedPreferences prefs(Context c) { return c.getSharedPreferences("reminder", Context.MODE_PRIVATE); }

    /** Next time at hh:mm strictly after `now` (plain logic, unit-tested). */
    static LocalDateTime nextTrigger(LocalDateTime now, int hour, int minute) { return ReminderTime.nextTrigger(now, hour, minute); }

    static void schedule(Context c) {
        SharedPreferences p = prefs(c);
        AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        PendingIntent pi = PendingIntent.getBroadcast(c, 7, new Intent(c, Reminder.class).setAction(ACTION), PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
        am.cancel(pi);
        if (!p.getBoolean("on", false)) return;
        LocalDateTime next = nextTrigger(LocalDateTime.now(), p.getInt("hour", 19), p.getInt("minute", 0));
        long at = next.atZone(ZoneId.systemDefault()).toInstant().toEpochMilli();
        // inexact but Doze-friendly; no exact-alarm permission needed (may arrive a few minutes late)
        am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, pi);
    }

    static void notifyIfNeeded(Context c) {
        int streak = 0, due = 0; String next = "", course = "";
        try {
            String raw = c.getSharedPreferences("widget", Context.MODE_PRIVATE).getString("data", null);
            if (raw != null) {
                JSONObject o = new JSONObject(raw);
                String today = WidgetProvider.dayKey(o.optInt("dayStart", 0), 0);
                if (today.equals(o.optString("lastActive"))) return;            // already studied today
                if (o.optJSONArray("restDays") != null) {
                    org.json.JSONArray r = o.optJSONArray("restDays");
                    for (int k = 0; k < r.length(); k++) if (today.equals(r.optString(k))) return; // rest day
                }
                String alive = o.optString("aliveUntil", "");
                streak = (!alive.isEmpty() && today.compareTo(alive) <= 0) ? o.optInt("streak", 0) : 0;
                due = ReminderTime.due(o, today); next = o.optString("next", ""); course = o.optString("course", "");
            }
        } catch (Exception ignored) { }
        NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
        nm.createNotificationChannel(new NotificationChannel(CHANNEL, "Daily reminder", NotificationManager.IMPORTANCE_DEFAULT));
        String title = streak > 0 ? "Keep your " + streak + "-day streak going" : "Time for a quick session";
        StringBuilder text = new StringBuilder();
        if (due > 0) text.append(due).append(due == 1 ? " review due" : " reviews due");
        if (!next.isEmpty()) { if (text.length() > 0) text.append(" · "); text.append("Next: ").append(next); }
        if (text.length() == 0) text.append("A few minutes is enough.");
        Intent open = new Intent(c, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP);
        PendingIntent pi = PendingIntent.getActivity(c, 8, open, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
        Notification n = new Notification.Builder(c, CHANNEL).setSmallIcon(R.drawable.ic_stat).setContentTitle(title).setContentText(text.toString())
            .setColor(0xFFB4C0FF).setContentIntent(pi).setAutoCancel(true).build();
        try { nm.notify(1, n); } catch (SecurityException ignored) { } // notifications turned off
    }
}
