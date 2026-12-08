"""Implements the application service layer."""

from typing import List
from expense_tracker.infrastructure_layer.expense import Expense
from expense_tracker.persistence_layer.file_persistence_wrapper \
    import FilePersistenceWrapper
from expense_tracker.persistence_layer.mysql_persistence_wrapper \
    import MySQLPersistenceWrapper


class AppServices():
    """AppServices Class Definition."""

    # Storage Choice Constants
    FILE = 'file'
    DATABASE = 'database'
    BOTH = 'both'

    def __init__(self, config: dict) -> None:
        """Initializes object."""
        self._config_dict = config
        self.expense_list: List[Expense] = []

    def add_expense(self, expense: Expense) -> None:
        """Add an expense to the expense list."""
        self.expense_list.append(expense)

    def filter_expenses(self, start_date: str, end_date: str,
                        category: str) -> List[Expense]:
        """Return the expenses that match the filters.

        An empty string means do not filter on that value.
        """
        # Dates in YYYY-MM-DD format can be compared as strings
        filtered_list = []
        for expense in self.expense_list:
            keep = True
            if start_date != '' and expense.date < start_date:
                keep = False
            if end_date != '' and expense.date > end_date:
                keep = False
            if category != '' and expense.category != category:
                keep = False
            if keep:
                filtered_list.append(expense)
        return filtered_list

    def save_expenses(self, storage: str, filename: str = '') -> None:
        """Save the expense list to a file, the database, or both."""
        wrappers = []
        if storage == AppServices.FILE or storage == AppServices.BOTH:
            wrappers.append(FilePersistenceWrapper(filename))
        if storage == AppServices.DATABASE or storage == AppServices.BOTH:
            wrappers.append(MySQLPersistenceWrapper(self._config_dict))

        for wrapper in wrappers:
            wrapper.save_expenses(self.expense_list)

    def open_expenses(self, storage: str, filename: str = '') -> None:
        """Replace the expense list with expenses from a file or the database."""
        if storage == AppServices.FILE:
            wrapper = FilePersistenceWrapper(filename)
        else:
            wrapper = MySQLPersistenceWrapper(self._config_dict)
        self.expense_list = wrapper.load_expenses()

    def export_expenses(self, filename: str) -> None:
        """Export the expense list to a CSV file."""
        wrapper = FilePersistenceWrapper(filename)
        wrapper.export_csv(self.expense_list)
