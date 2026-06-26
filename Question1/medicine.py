"""Entity class used by Question 1: Pharmacy Inventory System."""

from dataclasses import dataclass
from datetime import datetime


DATE_FORMAT = "%d/%m/%Y"


def validate_date(date_text: str) -> str:
    """Validate and normalise a date in DD/MM/YYYY format."""
    parsed = datetime.strptime(date_text, DATE_FORMAT)
    return parsed.strftime(DATE_FORMAT)


@dataclass
class Medicine:
    """Represents one pharmacy product stored in the inventory."""

    product_id: int
    name: str
    category: str
    price: float
    quantity: int
    expiry_date: str

    def __post_init__(self) -> None:
        if self.product_id <= 0:
            raise ValueError("Product ID must be a positive integer.")
        if not self.name.strip():
            raise ValueError("Medicine name cannot be empty.")
        if not self.category.strip():
            raise ValueError("Category cannot be empty.")
        if self.price < 0:
            raise ValueError("Price cannot be negative.")
        if self.quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.expiry_date = validate_date(self.expiry_date)

    def __str__(self) -> str:
        return (
            f"{self.product_id:<10} {self.name:<22} {self.category:<15} "
            f"RM {self.price:<8.2f} {self.quantity:<10} {self.expiry_date}"
        )
