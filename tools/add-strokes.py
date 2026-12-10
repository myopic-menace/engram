#!/usr/bin/env python3
"""Copy stroke-order data into an Engram course for its handwriting ("write") steps.

    python3 tools/add-strokes.py path/to/course-folder [--data path/to/hanzi-writer-data]

Finds every Chinese character used by "write" steps (and by vocabulary words when the
course sets "vocabWrite": true) and copies strokes/<character>.json into the course.
Without --data it downloads the hanzi-writer-data package with `npm pack` (needs npm).
Stroke data: Make Me a Hanzi / hanzi-writer-data, derived from Arphic fonts
(Arphic Public License); a credit file is written next to the data.
"""
import json, os, re, shutil, subprocess, sys, tarfile, tempfile

HAN = re.compile(r'[㐀-鿿豈-﫿]')
CREDIT = ("Stroke-order data from hanzi-writer-data (https://github.com/chanind/hanzi-writer-data),\n"
          "based on Make Me a Hanzi (https://github.com/skishore/makemeahanzi), derived from fonts by\n"
          "Arphic Technology, used under the Arphic Public License.\n")

def walk(o, found):
    if isinstance(o, dict):
        if o.get('type') == 'write':
            found.update(HAN.findall(str(o.get('chars') or o.get('char') or '')))
        for v in o.values(): walk(v, found)
    elif isinstance(o, list):
        for v in o: walk(v, found)

def needed(course):
    m = json.load(open(os.path.join(course, 'course.json'), encoding='utf-8'))
    found = set()
    if m.get('vocabWrite'):
        for v in m.get('vocab') or []: found.update(HAN.findall(str(v.get('word', ''))))
    for u in m.get('units') or []:
        for l in u.get('lessons') or []:
            p = os.path.join(course, l.get('src', ''))
            if os.path.isfile(p): walk(json.load(open(p, encoding='utf-8')), found)
    return sorted(found)

def fetch_data():
    tmp = tempfile.mkdtemp(prefix='hwd-')
    out = subprocess.run(['npm', 'pack', 'hanzi-writer-data', '--silent'], cwd=tmp, capture_output=True, text=True)
    if out.returncode: sys.exit('npm pack failed: ' + out.stderr.strip() + '\nInstall npm, or pass --data.')
    tgz = os.path.join(tmp, out.stdout.strip().splitlines()[-1])
    with tarfile.open(tgz) as t: t.extractall(tmp, filter='data') if hasattr(tarfile, 'data_filter') else t.extractall(tmp)
    return os.path.join(tmp, 'package')

def main(a):
    if not a or a[0] in ('-h', '--help'): print(__doc__); return
    course, data = a[0], None
    if '--data' in a: data = a[a.index('--data') + 1]
    chars = needed(course)
    if not chars: print('No write steps (or vocabWrite words) found.'); return
    data = data or fetch_data()
    dest = os.path.join(course, 'strokes'); os.makedirs(dest, exist_ok=True)
    missing = []
    for ch in chars:
        src = os.path.join(data, ch + '.json')
        if os.path.isfile(src): shutil.copyfile(src, os.path.join(dest, ch + '.json'))
        else: missing.append(ch)
    open(os.path.join(dest, 'CREDITS.txt'), 'w', encoding='utf-8').write(CREDIT)
    print('Copied %d characters into %s' % (len(chars) - len(missing), dest))
    if missing: print('No stroke data for: ' + ' '.join(missing))

if __name__ == '__main__': main(sys.argv[1:])
