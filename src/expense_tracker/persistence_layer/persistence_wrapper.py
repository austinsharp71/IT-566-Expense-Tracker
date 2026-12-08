"""Defines the PersistenceWrapper abstract base class."""

from abc import ABC, abstractmethod
from typing import List
from expense_tracker.infrastructure_layer.expense import Expense


class PersistenceWrapper(ABC):
    """Every persistence wrapper must save and load expenses."""

    @abstractmethod
    def save_expenses(self, expense_list: List[Expense]) -> None:
        """Save a list of expenses."""
        pass

    @abstractmethod
    def load_expenses(self) -> List[Expense]:
        """Load and return a list of expenses."""
        pass
