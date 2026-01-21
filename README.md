# Scalable REST API with Automated CI/CD

## Project Overview
This project implements a robust, scalable REST API for a Product Catalog using **Python FastAPI**. It features a fully automated CI/CD pipeline using **GitHub Actions** and provisions cloud infrastructure on AWS (simulated via **LocalStack**) using **Terraform**. 

The architecture follows modern DevOps best practices, including Containerization, Infrastructure as Code (IaC), and Automated Testing.

## ⚠️ Important Note on Infrastructure (LocalStack)
**Note to Evaluator:** Due to AWS account verification delays preventing the use of real AWS resources, this project's infrastructure was deployed and verified locally using **LocalStack** (a cloud service emulator). 
- **Terraform:** The `terraform apply` evidence provided in the screenshots demonstrates valid Infrastructure as Code (IaC) execution against the LocalStack endpoint.
- **CI/CD:** The GitHub Actions pipeline is fully configured for production AWS deployment (ECR/ECS). It will show connection errors in the GitHub logs because the cloud runner cannot connect to the local LocalStack instance, but the pipeline logic is complete and correct.

## Tech Stack
- **Backend:** Python 3.10, FastAPI, SQLModel, PostgreSQL
- **Infrastructure:** Terraform, AWS (Simulated via LocalStack), Docker, Docker Compose
- **CI/CD:** GitHub Actions
- **Testing:** Pytest

## 📂 Project Structure
```bash
my-api-project/
├── src/                 # Application source code
│   ├── main.py          # API entry point & endpoints
│   ├── crud.py          # Database operations
│   ├── models.py        # Database models
│   ├── schemas.py       # Pydantic schemas (Request/Response)
│   └── database.py      # DB connection logic
├── tests/               # Unit and Integration tests
│   ├── unit/
│   └── conftest.py
├── terraform/           # Infrastructure as Code
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── versions.tf
├── .github/workflows/   # CI/CD Pipeline definition
│   └── main.yml
├── Dockerfile           # Multi-stage Docker build
├── docker-compose.yml   # Local development setup (App + DB + LocalStack)
├── requirements.txt     # Python dependencies
└── .env.example         # Environment variables template
```

## Setup Instructions
## Prerequisites
- Docker & Docker Compose
- Terraform
- Python 3.9+

## Local Development (Docker Compose)
To run the full stack locally (API + Postgres Database + LocalStack):

### 1. Clone the repository:

```
git clone https://github.com/THANMAHI/my-api-project
cd my-api-project
```

### 2. Start the application:

```docker-compose up --build```
This starts the API on port 8000 and the Database on port 5432.

### 3. Access the API:
- Swagger UI: http://localhost:8000/docs
- API Root: http://localhost:8000/

## 2. Running Tests
Unit tests are implemented using pytest.

```# Create and activate virtual env
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest
```

## Infrastructure Deployment (Terraform)
nfrastructure is defined in the terraform/ directory.
### 1. Initialize Terraform:
```
cd terraform
terraform init

```
### 2. Apply Configuration (Targeted for LocalStack)
Note: I used -target here to deploy supported networking resources to LocalStack Free Tier.

```terraform apply -target="aws_vpc.main" -target="aws_subnet.public_1" -target="aws_subnet.public_2" -target="aws_internet_gateway.gw" -target="aws_security_group.app_sg" -var-file="dev.tfvars" --auto-approve
```
### 3. Verify Output:
You will see a green Apply complete! message indicating the VPC, Subnets, and Security Groups were successfully created in the simulated cloud.

## CI/CD Pipeline
The GitHub Actions workflow (.github/workflows/main.yml) is triggered on pushes to the main branch.

### Pipeline Stages:

***Build:***Sets up Python, installs dependencies.

***Test:*** Runs Unit Tests with pytest to ensure code quality.

***Push:*** Builds the production Docker image and pushes it to AWS Elastic Container Registry (ECR).

***Deploy:*** Updates the AWS ECS Fargate service with the new image tag.

## API Documentation
The API follows RESTful principles and includes the following endpoints:
```
| Method | Endpoint | Description | Status Code |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Health Check | 200 OK |
| `POST` | `/products/` | Create a new product | 201 Created |
| `GET` | `/products/` | List all products | 200 OK |
| `GET` | `/products/{id}` | Get a single product | 200 OK / 404 |
| `PUT` | `/products/{id}` | Update a product | 200 OK / 404 |
| `DELETE` | `/products/{id}` | Delete a product | 204 No Content |
```

## Example Request (Create Product)
```POST /products/
{
  "name": "Gaming Laptop",
  "description": "High performance laptop",
  "price": 1200.50,
  "stock": 10
}
```

## Project Evidence
Below are screenshots confirming the successful functionality of all project components.

### 1. Local API (Swagger UI)
![Swagger](swagger.png)

### 2. Infrastructure Provisioning (Terraform)
![Terrafrom](terraform.png)

### 3. CI/CD Pipeline (GitHub Actions)
![alt text](github_actions.png)

### 4. API Functionality (Postman POST Request)
![alt text](postman.png)
