import requests
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy.dialects.postgresql import insert
from models.customer import Customer

FLASK_BASE_URL = "http://mock-server:5000"


def fetch_all_customers():
    """Fetch all customers from Flask API, handling pagination automatically."""
    all_customers = []
    page = 1
    limit = 10

    while True:
        response = requests.get(
            f"{FLASK_BASE_URL}/api/customers",
            params={"page": page, "limit": limit}
        )
        response.raise_for_status()
        data = response.json()

        customers = data.get("data", [])
        all_customers.extend(customers)
        total = data.get("total", 0)
        if len(all_customers) >= total:
            break

        page += 1

    return all_customers


def parse_customer(raw: dict) -> dict:
    """Clean and convert raw JSON data into proper Python types."""
    return {
        "customer_id":     raw["customer_id"],
        "first_name":      raw["first_name"],
        "last_name":       raw["last_name"],
        "email":           raw["email"],
        "phone":           raw.get("phone"),
        "address":         raw.get("address"),
        "date_of_birth":   datetime.strptime(raw["date_of_birth"], "%Y-%m-%d").date() if raw.get("date_of_birth") else None,
        "account_balance": raw.get("account_balance"),
        "created_at":      datetime.fromisoformat(raw["created_at"]) if raw.get("created_at") else None,
    }


def upsert_customers(db: Session, customers: list) -> int:
    """Insert customers, updating existing records if they already exist."""
    if not customers:
        return 0

    parsed = [parse_customer(c) for c in customers]

    stmt = insert(Customer).values(parsed)
    stmt = stmt.on_conflict_do_update(
        index_elements=["customer_id"],
        set_={
            "first_name":      stmt.excluded.first_name,
            "last_name":       stmt.excluded.last_name,
            "email":           stmt.excluded.email,
            "phone":           stmt.excluded.phone,
            "address":         stmt.excluded.address,
            "date_of_birth":   stmt.excluded.date_of_birth,
            "account_balance": stmt.excluded.account_balance,
            "created_at":      stmt.excluded.created_at,
        }
    )

    db.execute(stmt)
    db.commit()

    return len(parsed)