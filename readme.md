# AUVREN | The art of storytelling

A cloud-powered photography portfolio, photography services and fine art e-commerce platform built using Amazon Web Services.

AUVREN demonstrates the practical implementation of cloud computing through infrastructure provisioning, application deployment, object storage, asynchronous messaging, access management and operational monitoring.

## Features

- Responsive photography portfolio with six photography collections.
- Photography services and fine art print catalogue.
- Shopping cart with persistent local storage.
- Server-side order validation and price calculation.
- Secure image delivery using S3 presigned URLs.
- Asynchronous order submission through Amazon SQS.
- Infrastructure monitoring through Amazon CloudWatch.

## Technology Stack

| Layer              | Technology                |
| ------------------ | ------------------------- |
| Frontend           | HTML5, CSS3, JavaScript   |
| Backend            | Python, FastAPI, Pydantic |
| Web Server         | Nginx                     |
| Cloud Provider     | AWS                       |
| Compute            | Amazon EC2                |
| Object Storage     | Amazon S3                 |
| Messaging          | Amazon SQS                |
| Networking         | Amazon VPC                |
| Access Management  | AWS IAM                   |
| Monitoring         | Amazon CloudWatch         |
| Process Management | systemd                   |
| Version Control    | Git and GitHub            |

## System Architecture

```mermaid
flowchart TD
    U[Customer Browser]

    subgraph AWS["AWS Cloud - Sydney Region"]
        subgraph VPC["Amazon VPC"]
            subgraph EC2["EC2 - Public Subnet"]
                N[Nginx]
                F[Static Frontend]
                B[FastAPI Backend]
                N --> F
                N --> B
            end
        end

        I[IAM Role]
        S3[Private S3 Bucket]
        Q[Amazon SQS]
        C[CloudWatch]

        I -. Authorizes .-> B
        B -->|Generate presigned URL| S3
        B -->|Submit order| Q
        EC2 -. Metrics .-> C
        Q -. Metrics .-> C
    end

    U -->|HTTP| N
    U -->|Presigned HTTPS request| S3
```

## AWS Implementation

| Service    | Implementation                                                       |
| ---------- | -------------------------------------------------------------------- |
| EC2        | Hosts the frontend and FastAPI backend on Ubuntu                     |
| S3         | Stores photography assets privately                                  |
| SQS        | Queues validated customer orders                                     |
| VPC        | Provides isolated virtual networking and internet connectivity       |
| IAM        | Provides resource-specific permissions without hardcoded access keys |
| CloudWatch | Monitors EC2 and SQS metrics and CPU threshold violations            |

## Application Workflow

1. The customer accesses the website through Nginx.
2. FastAPI generates temporary presigned URLs for photography assets.
3. The browser retrieves images directly from Amazon S3.
4. The customer selects products and submits an order.
5. FastAPI validates products, quantities and calculates the total.
6. The validated order is submitted to Amazon SQS.
7. The customer receives an order confirmation.
8. CloudWatch monitors infrastructure and queue performance.

## Project Structure

```text
AUVREN/
├── backend/
│   └── main.py
├── frontend/
│   ├── assets/
│   ├── css/
│   ├── js/
│   └── index.html
├── infrastructure/
│   ├── nginx.conf
│   └── auvren.service
├── docs/
│   ├── architecture/
│   └── screenshots/
│       ├── local-testing/
│       └── cloud-implementation/
├── .env.example
├── .gitignore
├── requirements.txt
└── readme.md
```

## Local Setup

Create and activate a Python virtual environment:

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and configure the following variables:

```dotenv
AWS_DEFAULT_REGION=ap-southeast-2
S3_BUCKET_NAME=your-bucket-name
SQS_QUEUE_URL=your-queue-url
```

Configure AWS authentication through the standard AWS credential provider chain with the required S3 and SQS permissions.

Start the application from the project root:

```bash
python -m uvicorn backend.main:app --reload
```

Access the application at `http://localhost:8000`.

## API Endpoints

| Method | Endpoint                    | Description                     |
| ------ | --------------------------- | ------------------------------- |
| GET    | `/api/health`               | Application health check        |
| POST   | `/api/orders`               | Validate and queue an order     |
| GET    | `/assets/images/{filename}` | Generate temporary image access |

## Security Implementation

- IAM role-based AWS authentication on EC2.
- Least-privilege S3 and SQS permissions.
- Private S3 bucket with public access blocked.
- Time-limited presigned URLs.
- Restricted SSH access.
- Environment-based resource configuration.
- Server-side order validation.
- Sensitive files excluded from version control.

## Monitoring

CloudWatch monitors:

- EC2 CPU utilization.
- Incoming and outgoing network traffic.
- EC2 status checks.
- SQS messages sent, received and pending.
- CPU utilization alarm with an 80% threshold.

## Testing and Validation

The application was tested locally and after cloud deployment.

| Test                        | Result         |
| --------------------------- | -------------- |
| Website availability        | Passed         |
| S3 image delivery           | Passed         |
| Cart persistence            | Passed         |
| Backend health check        | Passed         |
| Invalid product validation  | Passed locally |
| Invalid quantity validation | Passed locally |
| SQS order submission        | Passed         |
| End-to-end checkout         | Passed         |
| CloudWatch monitoring       | Configured     |

Implementation and testing evidence is available in the `docs/screenshots/` directory.

## Cloud Computing Concepts Demonstrated

- Infrastructure as a Service (IaaS)
- Cloud object storage
- Virtual private networking
- Asynchronous messaging
- Application-layer decoupling
- Identity and access management
- Cloud observability
- Environment-based configuration

## Future Enhancements

- Custom domain and HTTPS.
- Automated order processing workers.
- Persistent order database.
- Payment gateway integration.
- Load balancing and auto-scaling.
- CI/CD deployment pipeline.
- Automated alarm notifications.

## Project Status

Implemented and deployed on AWS as an academic cloud computing project and portfolio demonstration.

The current implementation demonstrates order submission rather than payment processing or order fulfillment. It uses HTTP for website access and is not intended for production transactions.

---

**AUVREN — The art of storytelling.**
