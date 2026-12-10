"""Loads a saved state from Engram 1.1 (SM-2 items, no 2.0 fields) and checks it comes up intact under 2.0."""
import asyncio, json
from playwright.async_api import async_playwright
CID='engram.calculus-first-look'
OLD={"v":1,"settings":{"accent":"#86DCCB","dayStart":0,"dailyLessons":2,"focusMinutes":15,"reviewBatch":20,"haptics":True,"reduceMotion":False},
 "folders":[{"id":"f1","name":"Fundamentals","open":True}],"meta":{CID:{"folder":"f1","added":1}},
 "progress":{CID:{"what-is-calculus":{"done":1,"last":1,"best":1,"runs":1},"limits":{"done":1,"last":1,"best":0.8,"runs":1}}},
 "srs":{CID+"|what-is-calculus|which-question":{"due":"2026-11-16","ivl":0,"ease":2.5,"reps":0,"lapses":0},
        CID+"|what-is-calculus|odometer":{"due":"2026-11-10","ivl":6,"ease":2.6,"reps":2,"lapses":0,"last":"2026-11-04"},
        CID+"|limits|hole-limit":{"due":"2026-11-10","ivl":1,"ease":2.3,"reps":1,"lapses":1,"last":"2026-11-09"},
        CID+"|card|limit-def":{"due":"2026-11-12","ivl":0,"ease":2.5,"reps":0,"lapses":0}},
 "days":{"2026-11-13":{"lessons":2,"reviews":0,"answered":8,"correct":7,"ms":300000,"steps":12,"dueStart":0}},"pages":{},"lastCourse":CID,"created":1,"sampleSeeded":True}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':412,'height':900},device_scale_factor=2); pg=await ctx.new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        # seed the old save before the app's scripts run (the app saves on page hide, which would overwrite a later injection)
        await ctx.add_init_script("if (!sessionStorage.getItem('seeded')) { sessionStorage.setItem('seeded', '1'); localStorage.setItem('engram-state', " + json.dumps(json.dumps(OLD)) + "); }")
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(900)
        S=json.loads(await pg.evaluate("JSON.stringify(Engram.state())"))
        print('v', S['v'], '| accent kept', S['settings']['accent'], '| new settings', S['settings']['retention'], S['settings']['newPerDay'], '| fields', all(k in S for k in ('intro','miss','pauses')))
        for k,v in S['srs'].items(): print('  ', k.split('|',1)[1], v)
        print('progress kept:', list(S['progress'][CID]), '| folder kept:', S['folders'][0]['name'])
        await pg.screenshot(path='/home/claude/engram/test/shots/migrated-today.png')
        await pg.click('button[data-review=""]'); await pg.wait_for_timeout(800)
        n=await pg.evaluate("Engram.Player._cur().queue.length"); print('review session opens with', n, 'items')
        print(errs or 'no errors'); await b.close()
asyncio.run(main())
