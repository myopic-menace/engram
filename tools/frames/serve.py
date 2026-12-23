#!/usr/bin/env python3
"""Serves the frame checker: /sdk and /web from the app, /course from a course folder."""
import http.server, os, sys, socketserver, urllib.parse
APP, COURSE, PORT = sys.argv[1], sys.argv[2], int(sys.argv[3])
HERE = os.path.dirname(os.path.abspath(__file__))


class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

    def translate_path(self, path):
        p = urllib.parse.unquote(urllib.parse.urlparse(path).path)
        for pre, root in (('/sdk/', APP + '/sdk/'), ('/web/', APP + '/web/'), ('/course/', COURSE + '/')):
            if p.startswith(pre):
                full = os.path.normpath(root + p[len(pre):])
                return full if full.startswith(os.path.normpath(root)) else '/nonexistent'
        return os.path.join(HERE, os.path.basename(p))

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()


socketserver.TCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(('127.0.0.1', PORT), H) as srv: srv.serve_forever()
