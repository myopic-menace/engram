package com.ev.engram;

import java.time.LocalDateTime;

/** Pure scheduling maths for the daily reminder (kept free of Android classes so it can be unit-tested). */
final class ReminderTime {
    private ReminderTime() {}
    /** The next time the clock reads hour:minute, strictly after now (so a reminder never fires twice in one minute). */
    static LocalDateTime nextTrigger(LocalDateTime now, int hour, int minute) {
        LocalDateTime t = now.withHour(hour).withMinute(minute).withSecond(0).withNano(0);
        return t.isAfter(now) ? t : t.plusDays(1);
    }
}
