"""
Simple Python Web Server for Reservoir Petrophysics Web Application
Serves the index.html file and any other static assets
"""

import http.server
import socketserver
import os
from pathlib import Path

# Change to the directory where this script is located
os.chdir(Path(__file__).parent)

PORT = 8000
HANDLER = http.server.SimpleHTTPRequestHandler

# Configure handler to serve index.html by default
class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/' or self.path == '':
            self.path = '/index.html'
        return http.server.SimpleHTTPRequestHandler.do_GET(self)
    
    def end_headers(self):
        # Enable CORS headers for development
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        return super().end_headers()

def run_server():
    """Start the HTTP server"""
    with socketserver.TCPServer(("", PORT), CustomHandler) as httpd:
        print(f"✓ Server is running at: http://localhost:{PORT}")
        print(f"✓ Open your browser and go to: http://localhost:{PORT}")
        print(f"✓ Press Ctrl+C to stop the server")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n✓ Server stopped.")

if __name__ == "__main__":
    run_server()
