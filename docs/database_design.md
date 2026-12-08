# Database Design

The `expense_tracker` database has two related tables.

## categories

| Column | Type | Notes |
|---|---|---|
| `id` | int UNSIGNED | Primary key, auto increment |
| `name` | varchar(50) | Unique category name |

## expenses

| Column | Type | Notes |
|---|---|---|
| `id` | int UNSIGNED | Primary key, auto increment |
| `expense_date` | date | YYYY-MM-DD |
| `category_id` | int UNSIGNED | Foreign key to `categories.id` |
| `description` | varchar(100) | |
| `amount` | decimal(10,2) | |

## Relationship

One category has many expenses. Each expense has one category. The foreign key `category_id_fk_constraint` links `expenses.category_id` to `categories.id`.

When the application saves an expense whose category is not in the `categories` table, it adds the category first.
