"""Defines the FilePersistenceWrapper class."""

import csv
import json
import os
from typing import List
from expense_tracker.infrastructure_layer.expense import Expense
from expense_tracker.persistence_layer.persistence_wrapper \
    import PersistenceWrapper


class FilePersistenceWrapper(PersistenceWrapper):
    """Saves expenses to and loads expenses from files."""

    def __init__(self, filename: str) -> None:
        """Initializes object."""
        self.filename = filename

    def save_expenses(self, expense_list: List[Expense]) -> None:
        """Write the expense list to a JSON file."""
        dict_list = []
        for expense in expense_list:
            dict_list.append(expense.to_dict())
        with open(self._get_file_path(), 'w') as f:
            f.write(json.dumps(dict_list))

    def load_expenses(self) -> List[Expense]:
        """Read a JSON file and return the list of expenses in it."""
        with open(self._get_file_path(), 'r') as f:
            dict_list = json.loads(f.read())

        expense_list = []
        for expense_dict in dict_list:
            expense = Expense()
            expense.date = expense_dict['date']
            expense.category = expense_dict['category']
            expense.description = expense_dict['description']
            expense.amount = expense_dict['amount']
            expense_list.append(expense)
        return expense_list

    def export_csv(self, expense_list: List[Expense]) -> None:
        """Write the expense list to a CSV file for Microsoft Excel."""
        # The csv package requires newline='' when opening the file
        with open(self._get_file_path(), 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Date', 'Category', 'Description', 'Amount'])
            for expense in expense_list:
                writer.writerow(expense.to_dict().values())

    ##### Private Utility Methods #####

    def _get_file_path(self) -> str:
        """Return the path to the file inside the data directory."""
        working_dir = os.getcwd()
        data_dir = 'data'
        data_dir_path = os.path.join(working_dir, data_dir)

        # Create data directory if it does not exist
        if not os.path.exists(data_dir_path):
            os.makedirs(data_dir_path)

        return os.path.join(data_dir_path, self.filename)
