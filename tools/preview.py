#!/usr/bin/env python3
"""Engram desktop preview — run the real Engram app in your browser to test courses.

  python3 preview.py path/to/course-folder [more folders or .zip files ...]

Then open http://localhost:8765 . Course folders are served live: edit a JSON or HTML
file and reload the page. Progress is kept in the browser (localStorage).
Needs only Python 3 (standard library). The `app/` folder from the kit must sit next
to this script (it contains the same web UI the Android app uses).
"""
import http.server, io, json, os, re, shutil, socketserver, sys, tempfile, urllib.parse, zipfile, webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
APP = None
for cand in (os.path.join(HERE, 'app'), os.path.join(HERE, '..', 'assets')):
    if os.path.isdir(os.path.join(cand, 'web')) and os.path.isdir(os.path.join(cand, 'sdk')):
        APP = os.path.abspath(cand); break
if not APP:
    sys.exit('Cannot find the app files (expected an "app" folder with web/ and sdk/ next to preview.py).')
WORK = tempfile.mkdtemp(prefix='engram-preview-')
COURSES = {}  # id -> folder
BIN = {}
ID_RE = re.compile(r'^[a-z0-9][a-z0-9._-]{1,79}$')


def find_root(folder):
    if os.path.isfile(os.path.join(folder, 'course.json')):
        return folder
    subs = [os.path.join(folder, d) for d in os.listdir(folder) if os.path.isdir(os.path.join(folder, d)) and not d.startswith(('.', '__MACOSX'))]
    if len(subs) == 1 and os.path.isfile(os.path.join(subs[0], 'course.json')):
        return subs[0]
    return None


def add_folder(folder):
    root = find_root(folder)
    if not root:
        raise ValueError('No course.json found at the top of the course')
    with open(os.path.join(root, 'course.json'), encoding='utf-8') as f:
        m = json.load(f)
    cid = m.get('id', '')
    if not ID_RE.match(cid):
        raise ValueError('course.json "id" is missing or invalid')
    prev = None
    if cid in COURSES:
        try:
            prev = json.load(open(os.path.join(COURSES[cid], 'course.json'), encoding='utf-8')).get('version')
        except Exception:
            prev = '?'
    if m.get('deck'):  # the app saves changes to decks, so it gets a copy and the folder stays as it is
        copy = tempfile.mkdtemp(dir=WORK)
        shutil.copytree(root, copy, dirs_exist_ok=True)
        root = copy
    COURSES[cid] = root
    return {'ok': True, 'id': cid, 'title': m.get('title'), 'version': m.get('version'), 'replaced': prev is not None, 'prevVersion': prev}


def add_zip(data):
    z = zipfile.ZipFile(io.BytesIO(data))
    if any(n == 'engram-backup.json' for n in z.namelist()):
        raise ValueError('This is an Engram backup, not a course.')
    dest = tempfile.mkdtemp(dir=WORK)
    for info in z.infolist():
        name = info.filename
        if name.startswith('/') or '..' in name.replace('\\', '/').split('/'):
            raise ValueError('Unsafe path in zip: ' + name)
    z.extractall(dest)
    return add_folder(dest)


class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send_json(self, obj, code=200):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def serve_file(self, path, head=False):
        if not os.path.isfile(path):
            self.send_error(404); return
        ctype = self.guess_type(path)
        if path.endswith('.json'):
            ctype = 'application/json'
        with open(path, 'rb') as f:
            b = f.read()
        self.send_response(200)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(b)))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        if not head:
            self.wfile.write(b)

    def route(self, head=False):
        u = urllib.parse.urlparse(self.path)
        p = urllib.parse.unquote(u.path)
        if p in ('/', '/index.html'):
            self.send_response(302); self.send_header('Location', '/app/index.html'); self.end_headers(); return
        if p == '/api/courses':
            out = []
            for cid, root in COURSES.items():
                try:
                    out.append({'manifest': json.load(open(os.path.join(root, 'course.json'), encoding='utf-8'))})
                except Exception as e:
                    print('! course.json in', root, 'is invalid:', e)
            return self.send_json(out)
        parts = [x for x in p.split('/') if x]
        if '..' in parts:
            return self.send_error(403)
        if parts[:1] == ['app']:
            return self.serve_file(os.path.join(APP, 'web', *parts[1:]), head)
        if parts[:1] == ['sdk']:
            return self.serve_file(os.path.join(APP, 'sdk', *parts[1:]), head)
        if parts[:1] == ['courses'] and len(parts) >= 3 and parts[1] in COURSES:
            return self.serve_file(os.path.join(COURSES[parts[1]], *parts[2:]), head)
        self.send_error(404)

    def do_GET(self):
        self.route()

    def do_HEAD(self):
        self.route(head=True)

    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        q = urllib.parse.parse_qs(u.query)
        n = int(self.headers.get('Content-Length') or 0)
        data = self.rfile.read(n) if n else b''
        try:
            if u.path == '/api/import':
                return self.send_json(add_zip(data))
            if u.path == '/api/deck':  # flashcard decks made in the app live in the preview's own folder
                m = json.loads(data)
                if not ID_RE.match(m.get('id', '')):
                    raise ValueError('Bad deck id')
                root = COURSES.setdefault(m['id'], tempfile.mkdtemp(dir=WORK))
                with open(os.path.join(root, 'course.json'), 'w', encoding='utf-8') as f:
                    json.dump(m, f)
                return self.send_json({'ok': True})
            if u.path == '/api/picture':
                name = q['name'][0]
                if not re.match(r'^[A-Za-z0-9][A-Za-z0-9._-]*$', name):
                    raise ValueError('Bad picture name')
                img = os.path.join(COURSES[q['id'][0]], 'img')
                os.makedirs(img, exist_ok=True)
                with open(os.path.join(img, name), 'wb') as f:
                    f.write(data)
                return self.send_json({'ok': True})
            if u.path in ('/api/bin', '/api/unbin'):
                cid = q.get('id', [''])[0]
                src, dst = (COURSES, BIN) if u.path == '/api/bin' else (BIN, COURSES)
                if cid in src:
                    dst[cid] = src.pop(cid)
                return self.send_json({'ok': cid in dst})
            if u.path == '/api/delete':
                COURSES.pop(q.get('id', [''])[0], None)
                return self.send_json({'ok': True})
        except Exception as e:
            return self.send_json({'ok': False, 'error': str(e)})
        self.send_error(404)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    port = 8765
    for a in sys.argv[1:]:
        if a.startswith('--port='):
            port = int(a.split('=', 1)[1])
    for a in args:
        try:
            r = add_zip(open(a, 'rb').read()) if a.lower().endswith('.zip') else add_folder(os.path.abspath(a))
            print('✓ loaded', r['id'], '—', r.get('title'))
        except Exception as e:
            print('✗', a, '—', e)
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    socketserver.ThreadingTCPServer.request_queue_size = 128  # five is the default, and a page opening several files at once can be turned away
    with socketserver.ThreadingTCPServer(('127.0.0.1', port), H) as srv:
        url = 'http://localhost:%d' % port
        print('Engram preview running at', url, '(Ctrl+C to stop)')
        if '--no-open' not in sys.argv:
            try:
                webbrowser.open(url)
            except Exception:
                pass
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass
    shutil.rmtree(WORK, ignore_errors=True)


if __name__ == '__main__':
    main()
