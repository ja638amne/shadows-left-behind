from argparse import ArgumentParser
from hashlib import sha256
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from functools import partial
import json
import sys
import webbrowser

ROOT = Path(__file__).resolve().parent

def verify_files():
    files = json.loads((ROOT / "files.json").read_text(encoding="utf-8"))
    problems = []
    for name, expected in files.items():
        path = ROOT / name
        if not path.is_file():
            problems.append(f"Missing: {name}")
        elif sha256(path.read_bytes()).hexdigest() != expected:
            problems.append(f"File is damaged or changed: {name}")
    if problems:
        raise ValueError("\n".join(problems) + "\nExtract the original ZIP again.")

class AppHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

def main():
    parser = ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Check the runtime and files, then exit.")
    parser.add_argument("--no-browser", action="store_true", help="Start without opening a browser.")
    args = parser.parse_args()
    print("Checking the bundled runtime and game files...", flush=True)
    verify_files()
    handler = partial(AppHandler, directory=str(ROOT))
    try:
        server = ThreadingHTTPServer(("127.0.0.1", 8765), handler)
    except OSError:
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    with server:
        print(f"Check passed (Python {sys.version.split()[0]}).", flush=True)
        if args.check:
            return
        url = f"http://127.0.0.1:{server.server_port}/"
        print(f"Open {url} if your browser does not open automatically.", flush=True)
        print("Keep this window open while playing. Close it or press Ctrl+C to stop.", flush=True)
        if not args.no_browser:
            try:
                webbrowser.open(url)
            except webbrowser.Error:
                pass
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        print(f"Could not start: {exc}", file=sys.stderr)
        sys.exit(1)
