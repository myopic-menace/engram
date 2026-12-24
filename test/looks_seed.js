/* Fills the running app with a full, uneven life: two weeks of days, lessons in every course, reviews due, misses, a deck with long names, folders. */
module.exports = async p => p.evaluate(async () => {
  const S = Engram.state(), L = EngramLogic, t = Engram.today(), C = Engram.courses();
  for (let i = 12; i >= 0; i--) S.days[L.addDays(t, -i)] = { lessons: i % 3 + 1, reviews: 12, answered: 30, correct: 26, ms: 9e5, steps: 20, rv: 10, rvOk: 9, dueStart: 8 };
  for (const c of Object.keys(C)) { const p = S.progress[c] = {}; for (const u of C[c].units || []) for (const l of u.lessons.slice(0, 2)) { p[l.id] = { done: Date.now(), best: .92, runs: 1 }; const les = await Engram.loadLesson(c, l.id), f = {}; les.steps.forEach((s, i) => f[s._key] = i % 4 ? 3 : 1); Engram.addLessonToSrs(c, les, f); } }
  for (const u of C['ev.mathematics2'].units) for (const l of u.lessons) S.progress['ev.mathematics2'][l.id] = { done: Date.now(), best: .97, runs: 2 }; // a finished course: 103/103
  S.cstats['ev.mathematics2'] = { a: 4210, c: 3920, ms: 1.3e8, rv: 12480 };
  Object.keys(S.srs).forEach((k, i) => { const it = S.srs[k]; it.due = L.addDays(t, i % 5 - 2); it.s = it.s || 3; it.d = it.d || 5; delete it.new; it.last = L.addDays(t, -6); it.reps = 2; if (i % 6 === 0) S.miss[k] = 2; });
  const img = (() => { const c = document.createElement('canvas'); c.width = 900; c.height = 600; const x = c.getContext('2d'); x.fillStyle = '#8c7'; x.fillRect(0, 0, 900, 600); x.fillStyle = '#354'; x.beginPath(); x.arc(450, 300, 200, 0, 7); x.fill(); return c.toDataURL('image/png').split(',')[1]; })();
  const id = Engram.Decks.create('Earth history and the dinosaurs that lived in it'); 
  Engram.Bridge.call('savePicture', { id, name: 'a.png', data: img });
  [['Trilobite', 'Extinct sea animal with a hard shell in three parts', 1], ['Pachycephalosaurus wyomingensis', 'Dome-headed plant eater from the late Cretaceous of North America, whose skull was up to twenty-five centimetres thick and may have been used for display or for butting rivals in the flank'], ['Mantle', 'The hot, thick layer of rock under the crust'], ['Fern', 'A plant with fronds that spreads by spores', 1], ['Moss', ''], ['Igneous rock', 'Rock made when magma or lava cools and hardens']].forEach((c, i) => C[id].cards.push(Object.assign({ id: 'c' + i, front: c[0], back: c[1] }, c[2] ? { img: 'img/a.png' } : {})));
  const map = (() => { const c = document.createElement('canvas'); c.width = 1000; c.height = 640; const x = c.getContext('2d'); x.fillStyle = '#fbfaf5'; x.fillRect(0, 0, 1000, 640); x.fillStyle = '#c96'; x.fillRect(120, 200, 760, 120); x.fillStyle = '#b53'; x.fillRect(120, 320, 760, 200); x.fillStyle = '#111'; x.font = '34px sans-serif'; [['Crust', 170, 130], ['Upper mantle and asthenosphere', 380, 130], ['Core', 700, 590]].forEach(w => x.fillText(w[0], w[1], w[2])); return c.toDataURL('image/png').split(',')[1]; })();
  Engram.Bridge.call('savePicture', { id, name: 'map.png', data: map });
  [['Crust', .16, .145, .1, .07], ['Upper mantle and asthenosphere', .37, .145, .52, .08], ['Core', .69, .865, .1, .07]].forEach((c, i) => C[id].cards.push({ id: 'b' + i, front: c[0], back: '', img: 'img/map.png', box: c.slice(1), size: [1000, 640] }));
  C[id].test = L.addDays(t, 9); Engram.Bridge.call('saveDeck', { deck: JSON.stringify(C[id]) }); Engram.Decks.plan(id);
  S.folders.push({ id: 'f1', name: 'A folder with quite a long name for a phone', open: true }); S.settings.remind = true;
  Engram.save(true); return id;
});
