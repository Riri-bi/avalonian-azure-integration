# Avalonian Azure Integration

Azure Functions | Python | REST APIs | Enterprise Integration

**Developer:** Ria Orolfo Vergara  
**Project started:** December 29, 2026  
**Status:** In Progress — Working Local Prototype

## Project Background

I started this project to expand my experience in data
integration and automation into enterprise application
integration using Azure Functions and REST APIs.

My previous professional experience includes Azure
Data Factory, data warehouse modernization, ETL
development, and business intelligence solutions.

For this project, I selected a booking-to-finance
integration scenario to explore how independent
business applications can exchange, validate,
transform, and process transactional data.

The current implementation uses simulated enterprise
applications and synthetic data.

## Business Scenario

When a customer booking is completed, the booking
information needs to be transferred to a financial
system to create a draft sales invoice.

Before transferring the information, the integration
must validate the transaction, transform the source
payload, and handle potential delivery failures
and duplicate requests.

## Current Architecture

```mermaid
flowchart TD
    A[Simulated Booking System] -->|HTTP POST| B[Azure Function]
    B --> C[Request Validation]
    C --> D[Booking to Invoice Transformation]
    D -->|REST API| E[Mock Business Central API]
    E --> F[Duplicate Detection]
    F --> G[Integration Response]
```

The integration currently runs locally using
Azure Functions Core Tools and a Python-based
mock destination API.

## Current Implementation

- HTTP-triggered Azure Function
- JSON request processing
- Required-field validation
- Financial amount validation
- Booking status and currency validation
- Booking-to-invoice transformation
- REST API communication
- HTTP error and timeout handling
- Application logging
- Duplicate request detection
- Conflicting invoice detection

## Technology Stack

| Technology | Purpose |
|---|---|
| Azure Functions | HTTP-triggered integration |
| Python | Validation and transformation |
| REST API | Communication between applications |
| JSON | Data exchange format |
| Python HTTP Server | Simulated financial destination |
| Git and GitHub | Version control |

## Integration Workflow

1. Receive a completed booking through an HTTP request.
2. Validate the incoming JSON payload.
3. Validate the required booking fields.
4. Check the transaction amount, currency, and status.
5. Transform the booking into a draft invoice.
6. Send the invoice to the mock financial API.
7. Check for duplicate or conflicting invoice records.
8. Return the integration result.

[View Azure Function implementation](function_app.py)

[View mock Business Central API](mock_business_central.py)

## Sample Booking Request

```json
{
    "booking_id": "BK-1001",
    "customer_id": "CUST-001",
    "amount": 250.00,
    "currency": "AUD",
    "status": "completed"
}
```

The Azure Function processes the incoming booking
and transforms it into the financial system's
expected invoice structure.

## Validation and Error Handling

| Scenario | Expected HTTP Status |
|---|---:|
| Valid booking | 200 |
| Missing required fields | 400 |
| Invalid transaction amount | 400 |
| Unsupported currency | 400 |
| Booking not completed | 400 |
| Conflicting invoice | 409 |
| Destination API HTTP failure | 502 |
| Destination API unavailable | 503 |

The current implementation uses Python logging
to record integration activity and errors.

## Duplicate Request Handling

The mock financial API uses the booking identifier
as the external invoice identifier.

If the same invoice is submitted again with identical
information, the API identifies it as a duplicate.

If an existing identifier is submitted with different
invoice information, the API returns a conflict.

The current duplicate detection mechanism uses
in-memory storage. This means records are lost
when the mock API restarts.

Persistent storage and production-level idempotency
are planned improvements.

## Technical Decisions

| Decision | Reason |
|---|---|
| Azure HTTP-triggered Function | Process incoming transactional requests |
| Python | Implement validation, transformation, and business rules |
| Decimal for monetary values | Avoid binary floating-point precision issues |
| Mock Business Central API | Test integration behavior without access to an actual enterprise environment |
| External invoice identifier | Identify duplicate and conflicting submissions |
| Local development | Validate the workflow before cloud deployment |

## Running the Project Locally

### Prerequisites

- Python
- Azure Functions Core Tools
- Git

### Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Start the Mock Destination API

In the first terminal:

```bash
python mock_business_central.py
```

The mock financial API runs on:

```text
http://localhost:7072/api/invoices
```

### Start Azure Functions

In a second terminal:

```bash
func start
```

The default local integration endpoint is:

```text
http://localhost:7071/api/ProcessBooking
```

### Submit a Test Request

Using PowerShell:

```powershell
$body = @{
    booking_id = "BK-1001"
    customer_id = "CUST-001"
    amount = 250.00
    currency = "AUD"
    status = "completed"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://localhost:7071/api/ProcessBooking" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

Submitting the same request again demonstrates
the mock API's duplicate detection behavior.

## Current Limitations

- The integration currently runs locally.
- Business Central is simulated rather than connected
  to an actual Dynamics 365 environment.
- The destination API URL is currently hardcoded.
- Duplicate detection is not persisted across restarts.
- Automated retries and monitoring are not yet implemented.
- OAuth 2.0 and managed identity integration are planned.
- Automated integration tests are planned.

## Development Roadmap

- [x] Initialize Azure Functions project
- [x] Implement HTTP-triggered function
- [x] Implement request validation
- [x] Develop booking-to-invoice transformation
- [x] Develop mock financial REST API
- [x] Implement duplicate detection
- [x] Implement basic error handling
- [ ] Externalize application configuration
- [ ] Implement automated integration tests
- [ ] Implement persistent idempotency
- [ ] Develop Azure Logic Apps workflow
- [ ] Deploy Azure Function to Azure
- [ ] Implement secure authentication
- [ ] Configure Application Insights
- [ ] Implement retry and recovery mechanisms
- [ ] Document operational support procedures

## Development Log

| Date | Milestone |
|---|---|
| 2026-12-29 | Azure Functions project initialization |
| 2026-12-29 | HTTP-triggered function development |
| 2026-12-29 | Booking validation and transformation |
| 2026-12-29 | Mock Business Central API implementation |
| 2026-12-29 | REST API integration and duplicate detection |
| 2026-12-29 | Initial GitHub repository publication |

## About the Developer

I am Ria Orolfo Vergara, a Business Intelligence
and Data Engineering professional with seven years
of industry experience.

This independent project builds on my experience
in data integration, Azure data warehousing,
and automation while extending my hands-on
skills in backend development and enterprise
application integration.