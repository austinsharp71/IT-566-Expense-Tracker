/* *********************************************
   Create the database user the application uses.
   ********************************************* */

START TRANSACTION;

CREATE USER IF NOT EXISTS 'expense_tracker_user'@'localhost';

GRANT USAGE ON *.* TO `expense_tracker_user`@`localhost`;
GRANT SELECT, INSERT, UPDATE, DELETE ON `expense_tracker`.*
TO `expense_tracker_user`@`localhost`;

COMMIT;
