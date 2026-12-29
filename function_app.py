import azure.functions as func
import json
import logging
from decimal import Decimal, InvalidOperation
import urllib.request
import urllib.error

app = func.FunctionApp(
    http_auth_level=func.AuthLevel.FUNCTION
)


@app.route(route="ProcessBooking", methods=["POST"])
def ProcessBooking(req: func.HttpRequest) -> func.HttpResponse:

    logging.info("Booking integration request received")

    try:
        booking = req.get_json()

        if not isinstance(booking, dict):
            raise ValueError("JSON object required")

        required_fields = [
            "booking_id",
            "customer_id",
            "amount",
            "currency",
            "status"
        ]

        missing = [
            field for field in required_fields
            if field not in booking
        ]

        if missing:
            raise ValueError(
                f"Missing fields: {', '.join(missing)}"
            )

        amount = Decimal(str(booking["amount"]))

        if not amount.is_finite() or amount <= 0:
            raise ValueError("Amount must be positive")

        if amount != amount.quantize(Decimal("0.01")):
            raise ValueError("Maximum of two decimal places")

        if booking["status"] != "completed":
            raise ValueError("Booking is not completed")

        if booking["currency"] != "AUD":
            raise ValueError("Unsupported currency")

        # Transform booking into a draft finance record.
        invoice = {
            "document_type": "sales_invoice_draft",
            "external_id": booking["booking_id"],
            "customer_number": booking["customer_id"],
            "amount": format(amount, ".2f"),
            "currency": booking["currency"],
            "integration_status": "validated"
        }
        # Send the finance draft to the mock destination API
        request = urllib.request.Request(
            "http://127.0.0.1:7072/api/invoices",
            data=json.dumps(invoice).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        try:
            with urllib.request.urlopen(
                request, timeout=10
            ) as response:

                result = json.loads(response.read())

                invoice["integration_status"] = "success"
                invoice["destination_status"] = result["status"]

                logging.info(
                    "Finance API delivery successful"
                )

        except urllib.error.HTTPError as error:
            logging.error("Destination HTTP error: %s", error.code)

            return func.HttpResponse(
                json.dumps({"status": "destination_error"}),
                status_code=409 if error.code == 409 else 502,
                mimetype="application/json"
            )

        except (urllib.error.URLError, TimeoutError):
            logging.error("Business Central API unavailable")

            return func.HttpResponse(
                json.dumps({"status": "destination_unavailable"}),
                status_code=503,
                mimetype="application/json"
            )
        logging.info("Booking successfully transformed")

        return func.HttpResponse(
            json.dumps(invoice),
            status_code=200,
            mimetype="application/json"
        )

    except (ValueError, InvalidOperation):
        logging.warning("Invalid booking data")

        return func.HttpResponse(
            json.dumps({
                "status": "failed",
                "message": "Invalid booking data"
            }),
            status_code=400,
            mimetype="application/json"
        )