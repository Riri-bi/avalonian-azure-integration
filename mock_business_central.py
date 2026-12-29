from http.server import BaseHTTPRequestHandler, HTTPServer
import json

invoices = {}


class BusinessCentralAPI(BaseHTTPRequestHandler):

    def do_POST(self):

        if self.path != "/api/invoices":
            self.respond(404, {"status": "not_found"})
            return

        try:
            length = int(self.headers["Content-Length"])
            invoice = json.loads(self.rfile.read(length))
            invoice_id = invoice["external_id"]

            if invoice_id in invoices:
                if invoices[invoice_id] != invoice:
                    self.respond(409, {"status": "conflict"})
                    return

                self.respond(200, {
                    "status": "duplicate",
                    "invoice_id": invoice_id
                })
                return

            invoices[invoice_id] = invoice

            self.respond(201, {
                "status": "created",
                "invoice_id": invoice_id
            })

        except (ValueError, KeyError, TypeError):
            self.respond(400, {"status": "invalid_request"})

    def respond(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 7072), BusinessCentralAPI)
    print("Mock Business Central API running on port 7072")
    server.serve_forever()