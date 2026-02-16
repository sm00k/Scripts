#This script is designed to create a backup copy of the database and delete obsolete copies.
#For correct operation, it is necessary to replace the value of the dbName variable with the
#name of the database and also specify the path to the configuration file for the cnf_file variable

#!/bin/bash

dbName=data_base_name
cnf_file="~/mysqldump.cnf"
mysqldump --defaults-extra-file="$cnf_file" "$dbName" > /home/user_name/backup/${dbName}_$(date +%F).sql
echo backup created $(date)
for file in /home/user_name/backup/*.sql; do
    if (( (($(date +%s) - $(stat -c %W ${file})) / 86400) > 7 )); then
	rm ${file}
    fi
    
done
