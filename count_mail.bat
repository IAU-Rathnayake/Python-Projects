@echo off
title Inbox Auditor - Top Senders
echo ---------------------------------------------------
echo Analyzing all emails... this might take a minute.
echo ---------------------------------------------------

:: Replace the path below with the actual location of your Python file
python "your-count_mail.py-file-path"

echo ---------------------------------------------------
echo Audit complete! Review the top domains above.
pause