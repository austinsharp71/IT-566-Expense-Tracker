/* *********************************************
   Drop the database user.
   ********************************************* */

START TRANSACTION;

DROP USER IF EXISTS 'expense_tracker_user'@'localhost';

COMMIT;
