from http.server import HTTPServer, BaseHTTPRequestHandler
import cgi
from urllib.parse import parse_qs # <-- ADDED THIS LINE

# --- WARNING ---
# This server is for EDUCATIONAL PURPOSES ONLY.
# DO NOT use this for any malicious activity.
# Run this ONLY on your own local network for demonstration.
# It is designed to show how easily credentials can be captured
# to teach people WHY they should never enter details on suspicious sites.
# --- WARNING ---

HOST_NAME = "localhost"  # Binds to 127.0.0.1 - only accessible from your machine
SERVER_PORT = 8080

HTML_CONTENT = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>ACME Corp - Secure Login</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f0f2f5; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .login-container { background-color: #fff; padding: 2rem; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); text-align: center; width: 300px; }
        h1 { color: #333; margin-bottom: 1.5rem; }
        input[type="text"], input[type="password"] { width: 100%; padding: 10px; margin-bottom: 1rem; border: 1px solid #ddd; border-radius: 4px; box-sizing: border-box; }
        button { width: 100%; padding: 10px; background-color: #007bff; color: white; border: none; border-radius: 4px; font-size: 16px; cursor: pointer; }
        button:hover { background-color: #0056b3; }
        .warning { color: red; font-weight: bold; margin-top: 1rem; }
    </style>
</head>
<body>
    <div class="login-container">
        <h1>ACME Corp</h1>
        <form action="/" method="post">
            <input type="text" name="username" placeholder="Username" required>
            <input type="password" name="password" placeholder="Password" required>
            <button type="submit">Sign In</button>
        </form>
        <p class="warning">EDUCATIONAL DEMO ONLY</p>
    </div>
</body>
</html>
"""

class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(bytes(HTML_CONTENT, "utf-8"))

    def do_POST(self):
        ctype, pdict = cgi.parse_header(self.headers.get('content-type'))
        
        if ctype == 'application/x-www-form-urlencoded':
            length = int(self.headers.get('content-length'))
            # --- THIS IS THE FIX ---
            # Changed cgi.parse_qs to just parse_qs
            postvars = parse_qs(self.rfile.read(length), keep_blank_values=1)
            
            # --- This is the part that demonstrates the "attack" ---
            # In a real attack, this data would be saved or sent to the attacker.
            # Here, we just print it to the console to show it was captured.
            username = postvars.get(b'username', [b''])[0].decode('utf-8')
            password = postvars.get(b'password', [b''])[0].decode('utf-8')
            
            print("\n" + "="*40)
            print("  !!! CREDENTIALS CAPTURED (DEMO) !!!")
            print(f"  Username: {username}")
            print(f"  Password: {password}")
            print("="*40 + "\n")
            print("This demonstrates how a fake login page captures user input.")
            print("Now, teach people to check the URL bar!")
        
        # Redirect the user back to the form after submission
        self.send_response(301)
        self.send_header('Location', '/')
        self.end_headers()

if __name__ == "__main__":
    webServer = HTTPServer((HOST_NAME, SERVER_PORT), MyServer)
    print(f"Educational Phishing Demo Server started at http://{HOST_NAME}:{SERVER_PORT}")
    print("Open your browser and navigate to the address above.")
    print("Enter any text into the form to see it captured in this console.")
    print("Use CTRL+C to stop the server.")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("\nServer stopped.")

