
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# Temporary account storage
accounts = {}

# Account structure
class Account(BaseModel):
    name: str
    initial_balance: float = Field(default=0, ge=0)


class Transaction(BaseModel):
    amount: float = Field(gt=0)


# 1. Create an account
@app.post("/accounts")
def create_account(account_id: int, account: Account):

    if account_id in accounts:
        raise HTTPException(status_code=400, detail="Account already exists")

    accounts[account_id] = {
        "name": account.name,
        "balance": account.initial_balance
    }

    return {
        "message": "Account created successfully",
        "account": accounts[account_id]
    }


# 2. View account details
@app.get("/accounts/{account_id}")
def view_account(account_id: int):

    if account_id not in accounts:
        raise HTTPException(status_code=404, detail="Account not found")

    return accounts[account_id]


# 3. Deposit money
@app.post("/accounts/{account_id}/deposit")
def deposit_money(account_id: int, transaction: Transaction):

    if account_id not in accounts:
        raise HTTPException(status_code=404, detail="Account not found")

    accounts[account_id]["balance"] += transaction.amount

    return {
        "message": "Deposit successful",
        "balance": accounts[account_id]["balance"]
    }


# 4. Withdraw money
@app.post("/accounts/{account_id}/withdraw")
def withdraw_money(account_id: int, transaction: Transaction):

    if account_id not in accounts:
        raise HTTPException(status_code=404, detail="Account not found")

    if accounts[account_id]["balance"] < transaction.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    accounts[account_id]["balance"] -= transaction.amount

    return {
        "message": "Withdrawal successful",
        "balance": accounts[account_id]["balance"]
    }


# 5. Check account balance
@app.get("/accounts/{account_id}/balance")
def check_balance(account_id: int):

    if account_id not in accounts:
        raise HTTPException(status_code=404, detail="Account not found")

    return {
        "account_id": account_id,
        "balance": accounts[account_id]["balance"]
    }
