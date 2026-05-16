"""
Simple one-command local server for QuantumChain website.
Run:  python3 server.py
Then open:  http://localhost:8765
"""
import http.server, webbrowser, threading, os

PORT = 8765
DIR  = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)
    def log_message(self, fmt, *args):   # suppress request noise
        pass

def open_browser():
    webbrowser.open(f"http://localhost:{PORT}")

if __name__ == "__main__":
    with http.server.HTTPServer(("", PORT), Handler) as httpd:
        print(f"✅  QuantumChain running → http://localhost:{PORT}")
        print("    Press Ctrl+C to stop.\n")
        threading.Timer(1.0, open_browser).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑  Server stopped.")
