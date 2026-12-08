"""Contains the definition for the Expense class."""

import json


class Expense():
    """Implements an Expense entity."""

    def __init__(self) -> None:
        self.date: str = ""
        self.category: str = ""
        self.description: str = ""
        self.amount: float = 0.0

    def __str__(self) -> str:
        return self.to_json()

    def __repr__(self) -> str:
        return self.to_json()

    def to_dict(self) -> dict:
        """Return the expense as a dictionary."""
        expense_dict = {}
        expense_dict['date'] = self.date
        expense_dict['category'] = self.category
        expense_dict['description'] = self.description
        expense_dict['amount'] = self.amount
        return expense_dict

    def to_json(self) -> str:
        """Return the expense as a JSON string."""
        return json.dumps(self.to_dict())
