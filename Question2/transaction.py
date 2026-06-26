"""Transaction entity class for Question 2."""

from dataclasses import dataclass
from datetime import datetime


DATE_FORMAT = "%d/%m/%Y"


def validate_date(date_text: str) -> str:
    parsed = datetime.strptime(date_text, DATE_FORMAT)
    return parsed.strftime(DATE_FORMAT)


@dataclass
class Transaction:
    """Represents one online-shopping customer transaction."""

    transaction_id: int
    customer_name: str
    product_name: str
    amount: float
    transaction_date: str

    def __post_init__(self) -> None:
        if self.transaction_id <= 0:
            raise ValueError("Transaction ID must be a positive integer.")
        if not self.customer_name.strip():
            raise ValueError("Customer name cannot be empty.")
        if not self.product_name.strip():
            raise ValueError("Product name cannot be empty.")
        if self.amount < 0:
            raise ValueError("Amount cannot be negative.")
        self.transaction_date = validate_date(self.transaction_date)

    def __str__(self) -> str:
        return (
            f"{self.transaction_id:<14} {self.customer_name:<20} "
            f"{self.product_name:<24} RM {self.amount:<9.2f} "
            f"{self.transaction_date}"
        )
