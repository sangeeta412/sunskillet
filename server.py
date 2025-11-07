#!/usr/bin/env python3
"""
Simple HTTP server for SunSkillet website
Run this script to start a local development server
"""

import http.server
import socketserver
import webbrowser
import os
import sys

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

def get_local_ip():
    """Get the local IP address for network sharing"""
    import socket
    try:
        # Connect to a remote address to determine local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"

def main():
    # Change to the directory where this script is located
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    Handler = MyHTTPRequestHandler
    
    try:
        # Bind to all interfaces (0.0.0.0) to allow network access
        with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
            local_ip = get_local_ip()
            
            print(f"🚀 SunSkillet website server running!")
            print(f"=" * 60)
            print(f"📍 Local access:  http://localhost:{PORT}")
            print(f"🌐 Network access: http://{local_ip}:{PORT}")
            print(f"📁 Serving from:  {os.getcwd()}")
            print(f"=" * 60)
            print(f"\n💡 Share this link with others on your network:")
            print(f"   http://{local_ip}:{PORT}")
            print(f"\n⏹️  Press Ctrl+C to stop the server\n")
            
            # Try to open browser automatically
            try:
                webbrowser.open(f'http://localhost:{PORT}')
            except:
                pass
            
            httpd.serve_forever()
            
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"❌ Port {PORT} is already in use.")
            print(f"💡 Try a different port or stop the other server.")
            sys.exit(1)
        else:
            raise
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped. Goodbye!")
        sys.exit(0)

if __name__ == "__main__":
    main()

