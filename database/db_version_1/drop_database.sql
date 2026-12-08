/* *********************************************
   Drop the expense_tracker database.
   This deletes all tables and data.
   ********************************************* */

START TRANSACTION;

DROP DATABASE IF EXISTS `expense_tracker`;

COMMIT;
