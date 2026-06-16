#!/bin/sh

# Colors
GREEN='\033[0;32m'
MAGENTA='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

printf "${MAGENTA}⏳ Waiting for MySQL...${NC}\n"

python -c "
import socket
import time
while True:
    try:
        with socket.create_connection(('db', 3306), timeout=1):
            break
    except OSError:
        print('\033[0;35m🕒 Database not ready, waiting...\033[0m')
        time.sleep(1)
"

printf "${CYAN}📦 Running database migrations...${NC}\n"

python manage.py migrate


printf "${GREEN}🚀 Starting Django server...${NC}\n"

python manage.py runserver 0.0.0.0:8000