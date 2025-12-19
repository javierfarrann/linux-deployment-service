from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "0.0.0.0"
PORT = 3000

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Hello from Javier! I'm learning DevOps")

server = HTTPServer((HOST, PORT), Handler)
print(f"Listening on {HOST}:{PORT}")
server.serve_forever()
