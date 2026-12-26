import com.ev.engram.CourseStore;
import org.json.*;
import java.io.*;
import java.nio.file.*;
import java.util.zip.*;

public class CourseStoreTest {
    static int fails = 0, passes = 0;
    static void check(boolean c, String msg) { if (c) passes++; else { fails++; System.out.println("FAIL: " + msg); } }
    static File zip(File dir, String name, String[][] entries) throws IOException {
        File f = new File(dir, name);
        try (ZipOutputStream z = new ZipOutputStream(new FileOutputStream(f))) {
            for (String[] e : entries) { z.putNextEntry(new ZipEntry(e[0])); z.write(e[1].getBytes("UTF-8")); z.closeEntry(); }
        }
        return f;
    }
    static String manifest(String id, String ver) {
        return "{\"format\":1,\"id\":\"" + id + "\",\"title\":\"T\",\"version\":\"" + ver + "\",\"units\":[{\"id\":\"u\",\"title\":\"U\",\"lessons\":[{\"id\":\"l\",\"title\":\"L\",\"steps\":[{\"type\":\"text\",\"md\":\"hi\"}]}]}]}";
    }
    public static void main(String[] a) throws Exception {
        File root = Files.createTempDirectory("cs").toFile(), tmp = Files.createTempDirectory("zips").toFile();
        CourseStore s = new CourseStore(root);
        // 1. plain import
        JSONObject r = s.importZip(zip(tmp, "a.zip", new String[][]{{"course.json", manifest("ev.test", "1.0.0")}, {"pages/p.html", "<p>x</p>"}}));
        check(r.optBoolean("ok"), "plain import ok: " + r);
        check(!r.optBoolean("replaced"), "not replaced");
        check(s.resolve("ev.test", "pages/p.html") != null, "file resolvable");
        check(s.resolve("ev.test", "../ev.test/course.json") != null, "normalised path inside course ok");
        check(s.resolve("ev.test", "../../state.json") == null, "path traversal blocked");
        check(s.list().length() == 1, "list has 1");
        // 2. nested folder + __MACOSX junk
        r = s.importZip(zip(tmp, "b.zip", new String[][]{{"My Course/course.json", manifest("ev.nested", "1")}, {"__MACOSX/My Course/._course.json", "junk"}, {"My Course/lessons/a.json", "{}"}}));
        check(r.optBoolean("ok"), "nested import ok: " + r);
        check(s.resolve("ev.nested", "lessons/a.json") != null, "nested file extracted");
        check(!new File(s.coursesDir(), "ev.nested/__MACOSX").exists(), "macosx skipped");
        // 3. replace keeps id, reports prev version
        r = s.importZip(zip(tmp, "c.zip", new String[][]{{"course.json", manifest("ev.test", "2.0.0")}}));
        check(r.optBoolean("ok") && r.optBoolean("replaced") && "1.0.0".equals(r.optString("prevVersion")), "replace reports prev version: " + r);
        check(s.resolve("ev.test", "pages/p.html") == null, "old files removed on update");
        // 4. zip slip
        r = s.importZip(zip(tmp, "d.zip", new String[][]{{"course.json", manifest("ev.slip", "1")}, {"../../evil.txt", "x"}}));
        check(!r.optBoolean("ok") && r.optString("error").contains("Unsafe"), "zip slip rejected: " + r);
        check(!new File(root.getParentFile(), "evil.txt").exists(), "no file written outside");
        check(s.resolve("ev.slip", "course.json") == null, "slip course not installed");
        // 5. bad id / missing manifest / bad json / not a zip / backup file
        check(!s.importZip(zip(tmp, "e.zip", new String[][]{{"course.json", manifest("Bad ID!", "1")}})).optBoolean("ok"), "bad id rejected");
        check(s.importZip(zip(tmp, "f.zip", new String[][]{{"readme.txt", "x"}})).optString("error").contains("No course.json"), "missing manifest message");
        check(s.importZip(zip(tmp, "g.zip", new String[][]{{"course.json", "{nope"}})).optString("error").contains("not valid JSON"), "bad json message");
        File notzip = new File(tmp, "h.zip"); Files.write(notzip.toPath(), "hello".getBytes());
        check(s.importZip(notzip).optString("error").contains("zip"), "not a zip message: " + s.importZip(notzip));
        check(s.importZip(zip(tmp, "i.zip", new String[][]{{"engram-backup.json", "{}"}, {"state.json", "{}"}})).optString("error").contains("backup"), "backup detected");
        // no temp dirs left behind
        String[] left = s.coursesDir().list((d, n) -> n.startsWith("."));
        check(left.length == 0, "no temp dirs left: " + String.join(",", left));
        // 6. state atomic write
        s.writeState("{\"v\":1}"); s.writeState("{\"v\":2}");
        check("{\"v\":2}".equals(s.readState()), "state roundtrip");
        // 7. backup round trip
        File bk = new File(tmp, "backup.zip");
        try (OutputStream o = new FileOutputStream(bk)) { s.exportBackup("{\"v\":3}", o); }
        File root2 = Files.createTempDirectory("cs2").toFile();
        CourseStore s2 = new CourseStore(root2);
        s2.importZip(zip(tmp, "j.zip", new String[][]{{"course.json", manifest("ev.other", "1")}}));
        String st = s2.importBackup(bk);
        check("{\"v\":3}".equals(st) && "{\"v\":3}".equals(s2.readState()), "backup state restored");
        check(s2.list().length() == 2 && s2.resolve("ev.other", "course.json") == null, "backup replaced courses: " + s2.list().length());
        try { s2.importBackup(zip(tmp, "k.zip", new String[][]{{"course.json", "{}"}})); check(false, "non-backup should throw"); }
        catch (IOException e) { check(e.getMessage().contains("isn't an Engram backup"), "non-backup message"); }
        // 9. damaged state falls back to the previous save
        s.writeState("{\"v\":10}"); s.writeState("{\"v\":11}");
        Files.write(new File(root, "state.json").toPath(), "{\"v\":1".getBytes());
        check("{\"v\":10}".equals(s.readState()), "corrupt state falls back to bak: " + s.readState());
        check(root.list((d, n) -> n.startsWith("state.corrupt-")).length == 1, "corrupt copy kept");
        check(!s.lostState(), "a recovered save is not a lost one");
        s.writeState("{\"v\":12}"); check("{\"v\":12}".equals(s.readState()), "state writable after recovery");
        // 10. interrupted import is repaired on next start
        File c = s.coursesDir();
        new File(c, ".tmp-abc/x").mkdirs();
        check(new File(c, "ev.test").renameTo(new File(c, ".old-123")), "simulate crash mid-replace");
        CourseStore s3 = new CourseStore(root);
        check(s3.resolve("ev.test", "course.json") != null, "interrupted replace restored old course");
        check(c.list((d, n) -> n.startsWith(".")).length == 0, "leftovers cleaned");
        // 11. built-in update only when installed with a different version
        r = s.importZip(zip(tmp, "u1.zip", new String[][]{{"course.json", manifest("ev.builtin", "1.0.0")}}), true);
        check(r.optBoolean("skipped") && s.resolve("ev.builtin", "course.json") == null, "onlyUpdate skips when not installed");
        s.importZip(zip(tmp, "u2.zip", new String[][]{{"course.json", manifest("ev.builtin", "1.0.0")}}));
        check(s.importZip(zip(tmp, "u3.zip", new String[][]{{"course.json", manifest("ev.builtin", "1.0.0")}}), true).optBoolean("skipped"), "onlyUpdate skips same version");
        r = s.importZip(zip(tmp, "u4.zip", new String[][]{{"course.json", manifest("ev.builtin", "1.1.0")}}), true);
        check(r.optBoolean("ok") && r.optBoolean("replaced"), "onlyUpdate updates newer version: " + r);
        s.delete("ev.builtin");
        // 12. flashcard decks
        String dk = "{\"format\":1,\"id\":\"deck.a\",\"title\":\"Rocks\",\"deck\":true,\"units\":[],\"cards\":[{\"id\":\"c1\",\"front\":\"Basalt\",\"back\":\"Dark lava rock\",\"img\":\"img/b.webp\"}]}";
        s.saveDeck(dk); s.savePicture("deck.a", "b.webp", new byte[]{1, 2, 3}); s.savePicture("deck.a", "unused.webp", new byte[]{9});
        check(s.resolve("deck.a", "img/b.webp") != null, "deck picture saved");
        for (String bad : new String[]{"../x.webp", "x.html", ".hid.png", "a/b.png"}) { boolean threw = false; try { s.savePicture("deck.a", bad, new byte[]{1}); } catch (IOException e) { threw = true; } check(threw, "picture name rejected: " + bad); }
        boolean refused = false; try { s.saveDeck(dk.replace("deck.a", "ev.test")); } catch (IOException e) { refused = true; }
        check(refused, "a deck can't overwrite a course");
        refused = false; try { s.savePicture("ev.test", "x.png", new byte[]{1}); } catch (IOException e) { refused = true; }
        check(refused, "pictures only go into decks");
        CourseStore s4 = new CourseStore(root);
        check(s4.resolve("deck.a", "img/b.webp") != null && s4.resolve("deck.a", "img/unused.webp") == null, "start-up clears only unused pictures");
        File shared = new File(tmp, "deck.zip"); try (OutputStream o = new FileOutputStream(shared)) { s.exportDeck("deck.a", o); }
        CourseStore other = new CourseStore(Files.createTempDirectory("cs3").toFile());
        r = other.importZip(shared);
        check(r.optBoolean("ok") && other.resolve("deck.a", "img/b.webp") != null, "a shared deck imports with its picture: " + r);
        // a hand-made file without units or card ids; a newer copy keeps the cards added here
        r = other.importZip(zip(tmp, "hand.zip", new String[][]{{"course.json", "{\"format\":1,\"id\":\"deck.a\",\"title\":\"Rocks 2\",\"deck\":true,\"cards\":[{\"front\":\"Granite!\",\"back\":\"x\"},{\"front\":\"Granite\",\"back\":\"y\",\"img\":\"img/b.webp\"}]}"}, {"img/b.webp", "new"}}));
        JSONObject dm = new JSONObject(new String(Files.readAllBytes(other.resolve("deck.a", "course.json").toPath()), "UTF-8")); JSONArray dc = dm.getJSONArray("cards");
        check(r.optBoolean("replaced") && dc.length() == 3 && dm.getJSONArray("units").length() == 0, "import merges own cards: " + dm);
        check(dc.getJSONObject(0).getString("id").equals("granite") && dc.getJSONObject(1).getString("id").equals("granite-2"), "steady ids: " + dc);
        check(dc.getJSONObject(2).getString("img").equals("img/2-b.webp") && other.resolve("deck.a", "img/2-b.webp") != null, "own picture kept beside a same-named one: " + dc);
        // several labels on one picture: it is kept once, and an import of the same picture isn't doubled
        String lb = "{\"format\":1,\"id\":\"deck.l\",\"title\":\"Cell\",\"deck\":true,\"units\":[],\"cards\":[{\"id\":\"a\",\"front\":\"Nucleus\",\"img\":\"img/p.webp\"},{\"id\":\"b\",\"front\":\"Wall\",\"img\":\"img/p.webp\"},{\"id\":\"c\",\"front\":\"Vacuole\",\"img\":\"img/p.webp\"}]}";
        for (String theirs : new String[]{"mine", "other"}) {
            s.saveDeck(lb); s.savePicture("deck.l", "p.webp", "mine".getBytes());
            r = s.importZip(zip(tmp, "lab.zip", new String[][]{{"course.json", "{\"format\":1,\"id\":\"deck.l\",\"title\":\"Cell\",\"deck\":true,\"cards\":[{\"id\":\"a\",\"front\":\"Nucleus\",\"img\":\"img/p.webp\"}]}"}, {"img/p.webp", theirs}}));
            dc = new JSONObject(new String(Files.readAllBytes(s.resolve("deck.l", "course.json").toPath()), "UTF-8")).getJSONArray("cards");
            String want = theirs.equals("mine") ? "img/p.webp" : "img/2-p.webp";
            check(r.optBoolean("ok") && dc.length() == 3 && dc.getJSONObject(1).getString("img").equals(want) && dc.getJSONObject(2).getString("img").equals(want) && new File(root, "courses/deck.l/img").list().length == (theirs.equals("mine") ? 1 : 2), "labels of one picture stay together: " + dc);
            s.delete("deck.l");
        }
        // a deck that comes with the app: an update keeps the test date, the name, changed cards and deletions made here
        String st0 = "{\"format\":1,\"id\":\"deck.s\",\"title\":\"Fossils\",\"deck\":true,\"starter\":true,\"version\":\"1.0.0\",\"cards\":[{\"id\":\"a\",\"front\":\"A\",\"back\":\"1\",\"img\":\"img/a.webp\"},{\"id\":\"b\",\"front\":\"B\",\"back\":\"1\"},{\"id\":\"c\",\"front\":\"C\",\"back\":\"1\"}]}";
        s.importZip(zip(tmp, "st0.zip", new String[][]{{"course.json", st0}, {"img/a.webp", "x"}}));
        s.saveDeck("{\"format\":1,\"id\":\"deck.s\",\"title\":\"My fossils\",\"deck\":true,\"starter\":true,\"version\":\"1.0.0\",\"test\":\"2027-02-01\",\"ask\":\"text\",\"gone\":[\"c\"],\"units\":[],\"cards\":[{\"id\":\"a\",\"front\":\"A\",\"back\":\"mine\",\"img\":\"img/a.webp\",\"mine\":true},{\"id\":\"b\",\"front\":\"B\",\"back\":\"1\"}]}");
        r = s.importZip(zip(tmp, "st1.zip", new String[][]{{"course.json", st0.replace("1.0.0", "1.1.0").replace("\"back\":\"1\"", "\"back\":\"2\"").replace("}]}", "},{\"id\":\"d\",\"front\":\"D\",\"back\":\"2\"}]}")}, {"img/a.webp", "x"}}), true);
        dm = new JSONObject(new String(Files.readAllBytes(s.resolve("deck.s", "course.json").toPath()), "UTF-8")); dc = dm.getJSONArray("cards");
        StringBuilder sb = new StringBuilder(); for (int i = 0; i < dc.length(); i++) sb.append(dc.getJSONObject(i).getString("id")).append(dc.getJSONObject(i).getString("back")).append(' ');
        check(r.optBoolean("replaced") && sb.toString().equals("b2 d2 amine ") && dm.getString("title").equals("My fossils") && dm.getString("test").equals("2027-02-01") && dm.getString("ask").equals("text") && dm.getString("version").equals("1.1.0"), "starter deck update keeps what was changed here: " + dm);
        check(s.resolve("deck.s", dc.getJSONObject(2).getString("img")) != null, "the changed card keeps its picture"); s.delete("deck.s");
        File bk2 = new File(tmp, "backup2.zip"); try (OutputStream o = new FileOutputStream(bk2)) { s.exportBackup("{\"v\":4}", o); }
        CourseStore s5 = new CourseStore(Files.createTempDirectory("cs4").toFile()); s5.importBackup(bk2);
        check(s5.resolve("deck.a", "img/b.webp") != null && s5.resolve("deck.a", "course.json") != null, "backup carries decks and pictures");
        // 13. the bin: removing keeps the course and its progress for 30 days
        check(s.toBin("deck.a", "{\"p\":1}") && s.resolve("deck.a", "course.json") == null && s.listBin().length() == 1, "removed deck waits in the bin");
        JSONObject bi = s.listBin().getJSONObject(0);
        check(bi.getString("id").equals("deck.a") && bi.getString("title").equals("Rocks") && bi.getInt("cards") == 1, "bin entry: " + bi);
        CourseStore s6 = new CourseStore(root); check(s6.listBin().length() == 1, "bin survives a restart");
        s.saveDeck(dk); boolean blocked = false; try { s.fromBin(bi.getString("key")); } catch (IOException e) { blocked = true; }
        check(blocked && s.listBin().length() == 1, "bringing back never overwrites a newer copy"); s.delete("deck.a");
        check(s.fromBin(bi.getString("key")).equals("{\"p\":1}") && s.resolve("deck.a", "img/b.webp") != null && s.resolve("deck.a", ".bin-info.json") == null && s.listBin().length() == 0, "brought back whole");
        blocked = false; try { s.fromBin("1_../x"); } catch (IOException e) { blocked = true; } check(blocked, "bad bin key refused");
        s.toBin("deck.a", null); s.sweepBin(System.currentTimeMillis() + 29L * 86400000); check(s.listBin().length() == 1, "kept on day 29");
        s.sweepBin(System.currentTimeMillis() + 31L * 86400000); check(s.listBin().length() == 0, "gone after day 30");
        s5.saveDeck(dk.replace("deck.a", "deck.mine")); s5.importBackup(bk2);
        check(s5.resolve("deck.mine", "course.json") == null && s5.listBin().length() == 1 && s5.listBin().getJSONObject(0).getString("id").equals("deck.mine"), "restore bins what the backup lacks");
        // 14. automatic backups: which ones go
        java.util.List<String> bn = java.util.Arrays.asList("engram-auto-2026-10-02.zip", "engram-auto-2026-10-30.zip", "engram-auto-2026-11-20.zip", "engram-auto-2026-12-01.zip", "engram-auto-2026-12-02.zip", "engram-auto-2026-12-03.zip", "engram-auto-2026-12-04.zip", "engram-auto-2026-09-09.zip");
        check(CourseStore.oldBackups(bn, java.util.Arrays.asList(1L, 1L, 1L, 1L, 1L, 1L, 1L, 1L)).toString().equals("[3, 0, 7]"), "old backups: " + CourseStore.oldBackups(bn, java.util.Arrays.asList(1L, 1L, 1L, 1L, 1L, 1L, 1L, 1L)));
        check(!CourseStore.oldBackups(bn, java.util.Arrays.asList(1L, 1L, 1L, 1L, 1L, 1L, 1L, 9L)).contains(7), "the biggest backup is never dropped");
        // 8. delete
        check(s.delete("ev.nested") && s.list().length() == 1, "delete");
        check(!s.delete("../x"), "delete rejects bad id");
        // a restore that can't save the progress (a full phone) leaves courses and progress as they were
        File fr = Files.createTempDirectory("cfull").toFile(); CourseStore full = new CourseStore(fr);
        full.importZip(zip(tmp, "keep.zip", new String[][]{{"course.json", manifest("ev.keep", "1")}})); full.writeState("{\"mine\":1}");
        File theirs = zip(tmp, "other.zip", new String[][]{{"engram-backup.json", "{}"}, {"state.json", "{\"theirs\":1}"}, {"courses/ev.other/course.json", manifest("ev.other", "1")}});
        File block = new File(fr, "state.tmp"); block.mkdirs(); new File(block, "x").mkdirs();
        try { full.importBackup(theirs); check(false, "a restore that can't save should say so"); } catch (IOException e) { check(true, ""); }
        check(full.resolve("ev.keep", "course.json") != null && full.resolve("ev.other", "course.json") == null, "failed restore keeps the courses");
        check(full.readState().contains("mine"), "failed restore keeps the progress");
        CourseStore.deleteTree(block); full.importBackup(theirs);
        check(full.resolve("ev.other", "course.json") != null && full.readState().contains("theirs") && full.listBin().length() == 1, "the same restore works once there is room");
        System.out.println("CourseStore tests: " + passes + " passed, " + fails + " failed");
        System.exit(fails == 0 ? 0 : 1);
    }
}
