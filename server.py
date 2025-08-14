import http.server
import socketserver
import urllib.parse
import random
import string

PORT = 8000
url_mapping = {} 


def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

class URLShortenerHandler(http.server.SimpleHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            # index.html
            try:
                with open("index.html", "rb") as file:
                    self.send_response(200)
                    self.send_header("Content-type", "text/html")
                    self.end_headers()
                    self.wfile.write(file.read())
            except FileNotFoundError:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b"index.html not found")
        else:
            
            short_code = self.path[1:]
            if short_code in url_mapping:
                self.send_response(302)
                self.send_header("Location", url_mapping[short_code])
                self.end_headers()
            else:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b"404 Not Found")

    def do_POST(self):
        if self.path == "/":
           
            content_length = int(self.headers["Content-Length"])
            post_data = self.rfile.read(content_length).decode()
            params = urllib.parse.parse_qs(post_data)
            long_url = params.get("url")[0]

           
            code = generate_short_code()
            url_mapping[code] = long_url
            short_link = f"http://127.0.0.1:{PORT}/{code}"

            
            result_html = f"""
            <!DOCTYPE html>
            <html lang="en">
            <head>
                <meta charset="UTF-8">
                <title>URL Shortened</title>
                <link rel="stylesheet" href="style.css">
            </head>
            <body>
                <div class="container">
                    <h1>Short URL Created!</h1>
                    <p><a href="{short_link}">{short_link}</a></p>
                    <p><a href="/">Shorten another URL</a></p>
                </div>
            </body>
            </html>
            """
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(result_html.encode())

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), URLShortenerHandler) as httpd:
        print(f"Server running at http://127.0.0.1:{PORT}")
        httpd.serve_forever()
