/* The Android side of Engram, played by the page itself: the app starts the way it does on a phone (EngramNative and __engramBoot),
   with courses from tools/preview.py. window.phone is the test's hand on it: phone.fail(method, answer) makes a call fail,
   phone.calls lists what the app asked for, phone.intents holds files opened from other apps. */
module.exports = (opt) => {
  if (window !== window.top) return; // a course's own page in a frame is not the app
  const api = (m, u, b) => { const x = new XMLHttpRequest(); x.open(m, u, false); x.send(b); return JSON.parse(x.responseText); };
  const later = (cb, r) => setTimeout(() => window.__engramCb(cb, JSON.stringify(r)), 30), ph = window.phone = { calls: [], bad: {}, intents: [], reminder: { on: false, hour: 19, minute: 0 }, voice: true };
  ph.fail = (m, r) => { ph.bad[m] = r; }; ph.asked = m => ph.calls.filter(c => c[0] === m).map(c => c[1]);
  const does = {
    getState: () => { const s = localStorage.getItem('phone-state'); return s === 'damaged' ? { lost: true } : { state: s }; },
    saveState: a => { localStorage.setItem('phone-state', a.state); return { ok: true }; },
    listCourses: () => ({ courses: api('GET', '/api/courses') }),
    seedSample: () => ({ results: [] }), pendingIntent: () => ph.intents.length ? { kind: 'import', result: ph.intents.shift() } : null,
    saveDeck: a => api('POST', '/api/deck', a.deck), diag: () => ({ version: 'test', crash: null, errors: '' }),
    reminder: a => { if ('on' in a) Object.assign(ph.reminder, a); return Object.assign({ allowed: true }, ph.reminder); },
    ttsInfo: () => ({ ready: ph.voice, starting: false, engines: [] }), speak: () => ph.voice ? { ok: true } : { ok: false, reason: 'no-voice' },
    shareText: () => ({ ok: true }), listBin: () => ({ items: [] }),
    autoBackup: a => { later(a.cb, { ok: true }); return { pending: true }; }, exportBackup: a => { later(a.cb, { ok: true }); return { pending: true }; },
    importBackup: a => { later(a.cb, ph.backup || { ok: false, cancelled: true }); return { pending: true }; }, importCourse: a => { later(a.cb, { ok: false, cancelled: true }); return { pending: true }; },
  };
  window.EngramNative = { call: (tok, m, json) => { const a = JSON.parse(json); ph.calls.push([m, a]); if (m in ph.bad && ph.bad[m]) { const r = ph.bad[m]; if (a.cb && !r.now) { later(a.cb, r); return '{"pending":true}'; } return JSON.stringify(r); } const r = does[m] && does[m](a); return r == null ? null : JSON.stringify(r); } };
  if (opt && opt.state !== undefined && !sessionStorage.seeded) { sessionStorage.seeded = 1; localStorage.setItem('phone-state', opt.state); }
  document.addEventListener('DOMContentLoaded', () => { if (window.phoneSetup) window.phoneSetup(ph); window.__engramBoot('t'); });
};
