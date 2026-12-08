"""Contains the definition for a ConsoleUI class.

Date: 6 December 2026
Project: Expense Tracker
Student: Austin Sharp
Class: IT-566: Computer Scripting Techniques
"""

import sys
from expense_tracker.infrastructure_layer.expense import Expense
from expense_tracker.service_layer.app_services import AppServices


class ConsoleUI():
    """Defines the ConsoleUI class."""

    def __init__(self, config: dict) -> None:
        """Initializes object."""
        self._config_dict = config
        self.app_services = AppServices(config)

    # Public Methods
    def display_menu(self) -> None:
        """Display the menu."""
        print(f"\n\n\t\tExpense Tracker Menu")
        print()
        print(f"\t1. Add Expense")
        print(f"\t2. Show All Expenses")
        print(f"\t3. Filter Expenses")
        print(f"\t4. Save Expenses")
        print(f"\t5. Open Expenses")
        print(f"\t6. Export Expenses To CSV File")
        print(f"\t7. Exit")
        print()

    def process_menu_choice(self) -> None:
        """Processes users menu choice."""
        menu_choice = input("\tMenu Choice: ")
        match menu_choice:
            case '1': self.add_expense()
            case '2': self.print_expenses(self.app_services.expense_list)
            case '3': self.filter_expenses()
            case '4': self.save_expenses()
            case '5': self.open_expenses()
            case '6': self.export_expenses()
            case '7': sys.exit()
            case _: print(f"\tInvalid Menu Choice {menu_choice}")

    def add_expense(self) -> None:
        """Prompt the user for an expense and add it to the list."""
        expense = Expense()
        expense.date = input("\tDate (YYYY-MM-DD): ")
        expense.category = input("\tCategory: ")
        expense.description = input("\tDescription: ")
        try:
            expense.amount = float(input("\tAmount: "))
        except ValueError:
            print("\tAmount must be a number. Expense not added.")
            return
        self.app_services.add_expense(expense)
        print("\tExpense added.")

    def print_expenses(self, expense_list: list) -> None:
        """Print a list of expenses to the console."""
        for expense in expense_list:
            print(f"\t{expense}")

    def filter_expenses(self) -> None:
        """Filter expenses by date range and/or category and print them."""
        print("\tPress Enter to skip a filter.")
        start_date = input("\tStart Date (YYYY-MM-DD): ")
        end_date = input("\tEnd Date (YYYY-MM-DD): ")
        category = input("\tCategory: ")
        filtered_list = self.app_services.filter_expenses(start_date,
                                                          end_date, category)
        self.print_expenses(filtered_list)

    def choose_storage(self, show_both: bool) -> str:
        """Ask the user where to save or open expenses."""
        print("\t1. JSON File")
        print("\t2. Database")
        if show_both:
            print("\t3. Both")
        choice = input("\tStorage Choice: ")
        if choice == '1':
            return AppServices.FILE
        if choice == '2':
            return AppServices.DATABASE
        if choice == '3' and show_both:
            return AppServices.BOTH
        return ''

    def save_expenses(self) -> None:
        """Save expenses to a JSON file, the database, or both."""
        storage = self.choose_storage(True)
        if storage == '':
            print("\tInvalid Storage Choice")
            return
        filename = ''
        if storage != AppServices.DATABASE:
            filename = input("\tJSON File Name: ")
        try:
            self.app_services.save_expenses(storage, filename)
            print("\tExpenses saved.")
        except Exception as e:
            print(f"\tProblem saving expenses: {e}")

    def open_expenses(self) -> None:
        """Open expenses from a JSON file or the database."""
        storage = self.choose_storage(False)
        if storage == '':
            print("\tInvalid Storage Choice")
            return
        filename = ''
        if storage == AppServices.FILE:
            filename = input("\tJSON File Name: ")
        try:
            self.app_services.open_expenses(storage, filename)
            print("\tExpenses opened.")
        except Exception as e:
            print(f"\tProblem opening expenses: {e}")

    def export_expenses(self) -> None:
        """Export expenses to a CSV file."""
        filename = input("\tCSV File Name: ")
        try:
            self.app_services.export_expenses(filename)
            print(f"\tExported {filename}")
        except Exception as e:
            print(f"\tProblem exporting file: {e}")

    def start(self) -> None:
        """Display the menu and process choices until the user exits."""
        while True:
            self.display_menu()
            self.process_menu_choice()
