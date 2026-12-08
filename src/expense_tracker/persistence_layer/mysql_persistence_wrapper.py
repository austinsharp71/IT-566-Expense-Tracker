"""Defines the MySQLPersistenceWrapper class."""

from mysql import connector
from typing import List
from expense_tracker.infrastructure_layer.expense import Expense
from expense_tracker.persistence_layer.persistence_wrapper \
    import PersistenceWrapper


class MySQLPersistenceWrapper(PersistenceWrapper):
    """Saves expenses to and loads expenses from the MySQL database."""

    def __init__(self, config: dict) -> None:
        """Initializes object."""
        # Database Configuration Constants
        self.DB_CONFIG = {}
        self.DB_CONFIG['database'] = config["database"]["database"]
        self.DB_CONFIG['user'] = config["database"]["user"]
        self.DB_CONFIG['host'] = config["database"]["host"]
        self.DB_CONFIG['port'] = config["database"]["port"]
        self.DB_CONFIG['use_pure'] = config["database"]["use_pure"]

        # SQL Query Constants
        self.SELECT_ALL_EXPENSES = \
            f"SELECT expense_date, name, description, amount " \
            f"FROM expenses, categories " \
            f"WHERE expenses.category_id = categories.id " \
            f"ORDER BY expense_date"

        self.DELETE_ALL_EXPENSES = \
            f"DELETE FROM expenses"

        self.SELECT_CATEGORY_ID = \
            f"SELECT id FROM categories WHERE name = %s"

        self.INSERT_CATEGORY = \
            f"INSERT INTO categories (name) VALUES (%s)"

        self.INSERT_EXPENSE = \
            f"INSERT INTO expenses " \
            f"(expense_date, category_id, description, amount) " \
            f"VALUES (%s, %s, %s, %s)"

    def save_expenses(self, expense_list: List[Expense]) -> None:
        """Replace the expenses in the database with the expense list."""
        connection = connector.connect(**self.DB_CONFIG)
        with connection:
            cursor = connection.cursor()
            with cursor:
                cursor.execute(self.DELETE_ALL_EXPENSES)
                for expense in expense_list:
                    category_id = self._get_category_id(cursor, expense.category)
                    cursor.execute(self.INSERT_EXPENSE,
                                   ([expense.date, category_id,
                                     expense.description, expense.amount]))
            connection.commit()

    def load_expenses(self) -> List[Expense]:
        """Return a list of all expenses in the database."""
        connection = connector.connect(**self.DB_CONFIG)
        with connection:
            cursor = connection.cursor()
            with cursor:
                cursor.execute(self.SELECT_ALL_EXPENSES)
                results = cursor.fetchall()

        expense_list = []
        for row in results:
            expense = Expense()
            expense.date = str(row[0])
            expense.category = row[1]
            expense.description = row[2]
            expense.amount = float(row[3])
            expense_list.append(expense)
        return expense_list

    ##### Private Utility Methods #####

    def _get_category_id(self, cursor, category_name: str) -> int:
        """Return the id of a category. Add the category if it is new."""
        cursor.execute(self.SELECT_CATEGORY_ID, ([category_name]))
        row = cursor.fetchone()
        if row is not None:
            return row[0]

        cursor.execute(self.INSERT_CATEGORY, ([category_name]))
        return cursor.lastrowid
