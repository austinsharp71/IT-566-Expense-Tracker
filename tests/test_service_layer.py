"""Service Layer Unit Tests."""
from context import Expense, AppServices


def make_expense(date, category, amount):
    expense = Expense()
    expense.date = date
    expense.category = category
    expense.description = 'Test'
    expense.amount = amount
    return expense


class TestServiceLayer:
    """Defines a group of related unit tests."""

    def test_filter_by_category(self):
        app_services = AppServices({})
        app_services.add_expense(make_expense('2026-01-05', 'Food', 40.0))
        app_services.add_expense(make_expense('2026-01-15', 'Rent', 1200.0))
        assert len(app_services.filter_expenses('', '', 'Food')) == 1

    def test_filter_by_date_range(self):
        app_services = AppServices({})
        app_services.add_expense(make_expense('2026-01-05', 'Food', 40.0))
        app_services.add_expense(make_expense('2026-01-15', 'Rent', 1200.0))
        result = app_services.filter_expenses('2026-01-10', '2026-01-31', '')
        assert len(result) == 1
        assert result[0].category == 'Rent'
