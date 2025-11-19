# Simple FTP Honeypot (Python)

This project is a basic FTP Honeypot built using Python.  
It listens on port 2121 and logs:

- Attacker username attempts  
- Password attempts  
- All executed FTP commands (LIST, PWD, QUIT, etc.)
- Attacker IP and port information

Log file: `ftp_honeypot.log`  
Main script: `ftp.py`


## Purpose
This project helps understand:
- How attackers try brute-force logins
- How fake services capture attacker behavior
- Basic network interaction and logging

