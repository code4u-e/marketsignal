"""Run MarketSignal locally: python run.py  (opens http://localhost:8000)

Only this computer can open it. Once opened, the app can be installed
("Install app" / "Add to Home Screen") and keeps working offline."""
import http.server
import os
import socketserver
import webbrowser


class Handler(http.server.SimpleHTTPRequestHandler):
    """Serves the app with the right file types so it can be installed and work offline."""
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".webmanifest": "application/manifest+json",
        ".woff2": "font/woff2",
        ".js": "text/javascript",
    }

    def log_message(self, fmt, *args):  # keep the terminal quiet
        pass


def main() -> None:
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    socketserver.TCPServer.allow_reuse_address = True

    server = None
    port = 8000
    for candidate in range(8000, 8011):
        try:
            server = socketserver.TCPServer(("127.0.0.1", candidate), Handler)
            port = candidate
            break
        except OSError:
            continue

    if server is None:
        raise RuntimeError("Could not bind any port between 8000 and 8010.")

    url = f"http://localhost:{port}/index.html"
    print(f"MarketSignal running at {url}  (press Ctrl+C to stop)")
    try:
        webbrowser.open(url)
    except Exception as exc:
        print(f"Could not open browser automatically: {exc}")

    try:
        with server:
            server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")


if __name__ == "__main__":
    main()
