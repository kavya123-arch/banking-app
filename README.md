# Banking Account Management API

## Project Description
A REST API developed using FastAPI to manage banking accounts. It allows users to create accounts, view account details, deposit money, withdraw money, and check account balances.

## Technologies Used
- Python
- FastAPI
- Pydantic
- Uvicorn
- Docker

## Project Structure

```text
banking_management/
│
├── main.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/accounts` | Create a new account |
| GET | `/accounts/{account_id}` | View account details |
| POST | `/accounts/{account_id}/deposit` | Deposit money |
| POST | `/accounts/{account_id}/withdraw` | Withdraw money |
| GET | `/accounts/{account_id}/balance` | Check account balance |

## How to Run the Project

### 1. Build Docker Image

```bash
docker build -t banking-app .
```

### 2. Run Docker Container

```bash
docker run -d -p 8001:8000 --name banking-container banking-app
```

### 3. Open Swagger UI

Visit:

```text
http://localhost:8001/docs
```

## Sample API Request

### Create Account

**POST `/accounts?account_id=101`**

```json
{
  "name": "Kavya",
  "initial_balance": 5000
}
```

### Deposit Money

**POST `/accounts/101/deposit`**

```json
{
  "amount": 2000
}
```

### Withdraw Money

**POST `/accounts/101/withdraw`**

```json
{
  "amount": 1000
}
```

## Features
1. Create new bank accounts.
2. View account details.
3. Deposit money into an account.
4. Withdraw money with insufficient-balance validation.
5. Check the current account balance.

## Note
This project uses temporary in-memory storage. Account information will be lost when the application restarts.
