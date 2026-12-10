package com.ev.engram;
import java.time.LocalDateTime;

public class ReminderTest {
    public static void main(String[] a) {
        int fails = 0;
        LocalDateTime noon = LocalDateTime.of(2026, 11, 15, 12, 0, 30);
        Object[][] cases = {
            {noon, 19, 0, LocalDateTime.of(2026, 11, 15, 19, 0)},     // later today
            {noon, 9, 30, LocalDateTime.of(2026, 11, 16, 9, 30)},     // already passed → tomorrow
            {noon, 12, 0, LocalDateTime.of(2026, 11, 16, 12, 0)},     // this very minute → tomorrow, never a double fire
            {LocalDateTime.of(2026, 12, 31, 23, 59), 7, 0, LocalDateTime.of(2027, 1, 1, 7, 0)}, // year rollover
        };
        for (Object[] c : cases) {
            LocalDateTime got = ReminderTime.nextTrigger((LocalDateTime) c[0], (Integer) c[1], (Integer) c[2]);
            if (!got.equals(c[3])) { fails++; System.out.println("FAIL: " + c[0] + " @" + c[1] + ":" + c[2] + " → " + got + ", expected " + c[3]); }
        }
        System.out.println("Reminder tests: " + (cases.length - fails) + "/" + cases.length + " passed");
        if (fails > 0) System.exit(1);
    }
}
