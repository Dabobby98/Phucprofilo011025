#!/usr/bin/env python3
import http.server
import socketserver
import os

class ReuseAddressHTTPServer(socketserver.TCPServer):
    allow_reuse_address = True
    
    def server_bind(self):
        import socket
        self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        super().server_bind()

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

if __name__ == "__main__":
    port = 5000
    print(f"Starting server on port {port}...")
    
    try:
        with ReuseAddressHTTPServer(("0.0.0.0", port), MyHTTPRequestHandler) as httpd:
            print(f"✅ Website running at http://0.0.0.0:{port}/")
            print("🎉 Your portfolio is now live with 'Le Huu Phuc' as the name!")
            httpd.serve_forever()
    except Exception as e:
        print(f"❌ Error: {e}")
        import sys
        sys.exit(1)