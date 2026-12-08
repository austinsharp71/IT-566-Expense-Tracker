/* *********************************************
   Insert starting categories and test expenses.
   ********************************************* */

START TRANSACTION;

USE `expense_tracker`;

INSERT INTO `categories` (`name`) VALUES
('Food'),
('Rent'),
('Transportation'),
('Utilities'),
('Entertainment'),
('Other');

INSERT INTO `expenses` (`expense_date`, `category_id`, `description`, `amount`) VALUES
('2026-01-05', 1, 'Groceries', 85.40),
('2026-01-01', 2, 'January rent', 1200.00),
('2026-01-09', 3, 'Gas', 42.15);

COMMIT;
