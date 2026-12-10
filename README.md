# Expense Tracker

A console program that lets you enter, filter, and print expenses. You can save expenses to a JSON file, to a MySQL database, or to both, open them again later, and export them to a CSV file that opens in Microsoft Excel.

## Project Structure

```
config/        expense_tracker_config.yaml (database connection settings)
database/      create_database.sh, drop_database.sh, and the SQL scripts in db_version_1
docs/          database_design.md
src/           main.py and the expense_tracker package
tests/         unit tests
build.sh       runs the project commands
Pipfile        packages for pipenv
```

The `src/expense_tracker` package has four layers:

| Layer | File | Class |
|---|---|---|
| Presentation | `presentation_layer/console_ui.py` | `ConsoleUI` |
| Service | `service_layer/app_services.py` | `AppServices` |
| Persistence | `persistence_layer/persistence_wrapper.py` | `PersistenceWrapper` (abstract base class) |
| Persistence | `persistence_layer/file_persistence_wrapper.py` | `FilePersistenceWrapper` |
| Persistence | `persistence_layer/mysql_persistence_wrapper.py` | `MySQLPersistenceWrapper` |
| Infrastructure | `infrastructure_layer/expense.py` | `Expense` |

## Requirements

- Python 3.12
- pipenv
- MAMP with MySQL running, and the `mysql` client on your PATH
- Git Bash on Windows

## Setup

Start MAMP, then from the project directory run:

```
chmod +x build.sh database/create_database.sh database/drop_database.sh
./build.sh --install
./build.sh --initialize_database
```

The database settings are in `config/expense_tracker_config.yaml`. MAMP on Windows uses port 3306. MAMP on macOS uses port 8889.

## build.sh Commands

| Command | What it does |
|---|---|
| `./build.sh` | Checks for required tools and shows help |
| `./build.sh --install` | Installs the packages in the Pipfile |
| `./build.sh --runmain` | Runs the application |
| `./build.sh --runtests` | Runs the unit tests |
| `./build.sh --createdb` | Creates the database, tables, user, and test data |
| `./build.sh --dropdb` | Drops the database and user |
| `./build.sh --initialize_database` | Drops, then creates the database |

## How to Use

| Choice | What it does |
|---|---|
| 1 | Add an expense: date, category, description, and amount |
| 2 | Show all expenses |
| 3 | Filter expenses by start date, end date, and/or category. Press Enter to skip a filter. |
| 4 | Save expenses to a JSON file, the database, or both |
| 5 | Open expenses from a JSON file or the database |
| 6 | Export expenses to a CSV file for Excel |
| 7 | Exit |

- Type dates as YYYY-MM-DD, for example `2026-01-09`.
- Type the whole file name, including `.json` or `.csv`.
- Files are saved in the `data` directory.
- Saving to the database replaces the expenses in the database with the ones in the program.
