# Django Python CRUD Application

A Django-based application with Role-Based Authentication (Admin & User), CRUD capabilities, and MySQL database integration.

---

## 🛠️ Environment Variables Configuration

The application uses environment variables for configuration. Create a `.env` file in the root directory of the project and add the following configuration:

```env
SECRET_KEY=django-insecure-2r7^kn^_&l&jw=%h6i21j36w5x^5%446_9+ijt9tb_0@0j9wb^
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Django DB Settings
DB_NAME=django_db
DB_USER=django_user
DB_PASSWORD=django_password
DB_HOST=db
DB_PORT=3306

# MySQL Container Settings
MYSQL_DATABASE=django_db
MYSQL_USER=django_user
MYSQL_PASSWORD=django_password
MYSQL_ROOT_PASSWORD=root_password
```

> [!IMPORTANT]
> The `.env` file is ignored by Git and Docker (via `.gitignore` and `.dockerignore`) to protect sensitive credentials.

---

## 🚀 Running With Docker (Using Docker Compose)

Follow these steps to build and run both the Django web application and MySQL database using Docker Compose:

### 1. Build and Start Services
Start the application and database containers in detached (background) mode:
```bash
docker compose up -d --build
```
Once the containers are running, open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

### 2. Run Database Migrations inside Docker
Apply migrations inside the running Django container:
```bash
docker compose exec web python manage.py migrate
```

### 3. Create a Django Superuser inside Docker
Create an admin account to access the admin panel:
```bash
docker compose exec web python manage.py createsuperuser
```

### 4. Stopping the Services
To stop and remove the containers:
```bash
docker compose down
```

---

## 🛢️ Inspecting the MySQL Database

You can connect directly to the MySQL container to query the tables.

### 1. Connect to the MySQL shell in the container
Run the following command (enter the `MYSQL_ROOT_PASSWORD` defined in `.env` when prompted):
```bash
docker exec -it mysql-container mysql -u root -p
```

### 2. View Database Tables
Inside the MySQL shell:
```sql
-- Select the Django database
USE django_db;

-- Show list of created tables
SHOW TABLES;
```

---

## 💻 Running Without Docker (Locally)

If you prefer to run the application locally on your host machine:

> [!NOTE]
> Make sure you have a local MySQL server running on your host machine, and update `DB_HOST` in your `.env` file to `127.0.0.1` instead of `db`.

### 1. Create and Activate Virtual Environment
```bash
# Create a virtual environment
python3 -m venv venv

# Activate on macOS/Linux:
source venv/bin/activate

# Activate on Windows (Command Prompt):
# venv\Scripts\activate.bat

# Activate on Windows (PowerShell):
# venv\Scripts\Activate.ps1
```

### 2. Install Dependencies
Ensure you have the development files for MySQL client installed on your system (e.g. `default-libmysqlclient-dev` for Debian/Ubuntu or `mysql` via Homebrew on macOS), then install packages:
```bash
pip install -r requirements.txt
```

### 3. Run Database Migrations
```bash
python manage.py migrate
```

### 4. Start the Development Server
```bash
python manage.py runserver
```
Once started, open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.
