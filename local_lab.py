from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import html

class TrainingLab(BaseHTTPRequestHandler):

    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        user_input = params.get("name", [""])[0]
        safe_input = html.escape(user_input)

        page = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Cybersecurity Training Lab</title>
        </head>
        <body>
            <h1>My Local Cybersecurity Lab</h1>

            <h2>Input Validation Exercise</h2>

            <form method="GET">
                <label>Enter a test name:</label>
                <input type="text" name="name">
                <button type="submit">Submit</button>
            </form>

            <p>You entered: {safe_input}</p>

            <p>Security feature: HTML escaping is enabled.</p>
            <p>Environment: Localhost only</p>
        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(page.encode("utf-8"))

server = HTTPServer(("127.0.0.1", 8000), TrainingLab)

print("Local Cybersecurity Lab is running!")
print("Open http://127.0.0.1:8000")

server.serve_forever()
