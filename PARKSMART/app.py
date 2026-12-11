"""A small local web interface for the PARKSMART Python program."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from parksmart import calculate_fee


class ParkingHandler(BaseHTTPRequestHandler):
    """Show the web page and calculate fees using the Python function."""

    def send_json(self, data, status=200):
        """Send a JSON response to the browser."""
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        """Open the PARKSMART page in the browser."""
        if self.path not in ["/", "/index.html"]:
            self.send_error(404, "Page not found")
            return

        page = Path(__file__).with_name("index.html").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)

    def do_POST(self):
        """Check the submitted details and return the parking fee."""
        if self.path != "/calculate":
            self.send_json({"error": "Page not found."}, 404)
            return

        try:
            size = int(self.headers.get("Content-Length", 0))
            details = json.loads(self.rfile.read(size))
            vehicle_type = str(details.get("vehicle_type", "")).strip().lower()
            hours = details.get("hours")
            minutes = details.get("minutes")

            if vehicle_type not in ["car", "bike"]:
                self.send_json({"error": "Choose car or bike."}, 400)
                return

            # Only accept whole-number hours and minutes
            if (type(hours) is not int) or (type(minutes) is not int):
                self.send_json({"error": "Enter whole numbers for hours and minutes."}, 400)
                return

            if hours < 0 or minutes < 0 or minutes >= 60:
                self.send_json({"error": "Duration cannot be negative. Minutes must be from 0 to 59."}, 400)
                return

            # Use the same Python fee calculation as the command-line program
            fee = calculate_fee(vehicle_type, hours, minutes)
            self.send_json({"fee": fee})

        except (ValueError, TypeError, json.JSONDecodeError):
            self.send_json({"error": "Invalid request. Please check the entered values."}, 400)

    def log_message(self, format_string, *args):
        """Keep the terminal output simple while the local app is running."""
        return


def main():
    """Start the PARKSMART web app on this computer only."""
    server = HTTPServer(("127.0.0.1", 8000), ParkingHandler)
    print("PARKSMART is running at http://127.0.0.1:8000")
    print("Press Ctrl+C to stop the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPARKSMART server stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
