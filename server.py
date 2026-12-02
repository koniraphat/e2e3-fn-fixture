import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
class H(BaseHTTPRequestHandler):
    def _send(self):
        body = json.dumps({"source": "git-dockerfile", "rev": os.environ.get("REV", "r1"), "env": os.environ.get("E2E3_FN", ""), "sm": os.environ.get("E2E_SM_KEY", ""), "path": self.path, "method": self.command}).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(body)
        print("e2e3-fn-git", self.command, self.path, flush=True)
    do_GET = _send
    do_POST = _send
HTTPServer(("", int(os.environ.get("PORT", "8080"))), H).serve_forever()
