#!/bin/bash
# Drop the expense_tracker database and its user.
# Run from the database directory: ./drop_database.sh

# create logs directory if not there
mkdir -p logs

d=$(date)
echo $d

echo "Running DB Version 1 Drop Scripts..."
echo $d': Dropping database...' | tee -a logs/drop_database.log
mysql < db_version_1/drop_database.sql 2>&1 | tee -a logs/drop_database.log
echo $d': Dropping user...' | tee -a logs/drop_user.log
mysql < db_version_1/drop_user.sql 2>&1 | tee -a logs/drop_user.log
