package com.ev.engram;

import org.json.JSONObject;

import java.time.LocalDateTime;
import java.util.Iterator;

/** Pure scheduling maths for the daily reminder (kept free of Android classes so it can be unit-tested). */
final class ReminderTime {
    private ReminderTime() {}
    /** The next time the clock reads hour:minute, strictly after now (so a reminder never fires twice in one minute). */
    static LocalDateTime nextTrigger(LocalDateTime now, int hour, int minute) {
        LocalDateTime t = now.withHour(hour).withMinute(minute).withSecond(0).withNano(0);
        return t.isAfter(now) ? t : t.plusDays(1);
    }

    /** Reviews due on a day, from what the app saved when it was last open: a count for each of the days after that. */
    static int due(JSONObject o, String day) {
        JSONObject on = o.optJSONObject("dueOn");
        String best = null;
        if (on != null) for (Iterator<String> it = on.keys(); it.hasNext(); ) {
            String k = it.next();
            if (k.compareTo(day) <= 0 && (best == null || k.compareTo(best) > 0)) best = k;
        }
        return best == null ? o.optInt("due", 0) : on.optInt(best, 0);
    }
}
