# data5510_final_project

# Notes
There is a lot I want to change but I am out of time. An improved version will exist in the file called secondary.py so you can see what was current at the due date and I can still make it better.

## Crontab

The cronjob is set up with this configuration: 0 9 * * * /home/ubuntu/.data5510_venv/bin/python3 data5510_final_project/main.py  >> /home/ubuntu/cron_9am.log 2>&1