"""Persistence Layer Unit Tests."""
from context import Expense, FilePersistenceWrapper, MySQLPersistenceWrapper
import yaml
import os


def get_config():
    working_dir = os.getcwd()
    config_file_path = os.path.join(working_dir, 'config',
                                    'expense_tracker_config.yaml')
    with open(config_file_path, 'r') as f:
        config_dict = yaml.safe_load(f)
    return config_dict


def make_expense():
    expense = Expense()
    expense.date = '2026-01-05'
    expense.category = 'Food'
    expense.description = 'Groceries'
    expense.amount = 40.0
    return expense


class TestPersistenceLayer:
    """Defines a group of related unit tests."""

    def test_save_and_load_json_file(self):
        wrapper = FilePersistenceWrapper('unit_test.json')
        wrapper.save_expenses([make_expense()])
        expense_list = wrapper.load_expenses()
        assert len(expense_list) == 1
        assert expense_list[0].to_dict() == make_expense().to_dict()

    def test_load_expenses_from_database(self):
        # Needs MAMP running and the database created
        wrapper = MySQLPersistenceWrapper(get_config())
        expense_list = wrapper.load_expenses()
        assert isinstance(expense_list, list)
