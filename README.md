# network_health_monitor
# Automated Server Health & Network Monitoring System with AI Alert

A full-stack web application built with **Python** and **Django** to monitor network devices and server health in real time. The system tracks uptime, latency, and connection history, visualizes network topology and performance trends using **Chart.js**, and sends automated email alerts when anomalies or downtime are detected.

---

## Key Features

- **Real-Time Device & Server Monitoring:** Automated ICMP Ping checks to track online/offline status, response times, and last-seen timestamps across multiple network devices.
- **Intelligent Anomaly & Email Alerts:** Automatically triggers SMTP email notifications when a monitored server or device goes offline, preventing duplicate alert spam with smart state tracking.
- **Interactive Analytics & Uptime History:** Visualizes device uptime percentages and historical performance logs using **Chart.js** graphs.
- **Network Topology View:** Dedicated topology dashboard to inspect connected devices and overall infrastructure health at a glance.
- **Device Management (CRUD):** Easily add, edit, organize, and remove servers or network endpoints from the dashboard.
- **Role-Based User Authentication:** Secure login and account management module (`accounts`) to protect monitoring dashboards and configuration settings.

---

## Tech Stack

- **Backend:** Python, Django 6.x
- **Frontend:** HTML5, CSS3, JavaScript, Chart.js
- **Database:** MySQL (configurable via environment variables)
- **Networking & Alerts:** ICMP Ping (`network.py`), SMTP Email Backend (`smtplib` / Django Mail)
- **Version Control:** Git & GitHub

---

## Project Structure

```text
network_health_monitor/
├── accounts/                  # User authentication and login management
├── devices/                   # Core monitoring logic, ping utility, models, and views
│   ├── migrations/            # Database schema migrations (uptime, history, alerts)
│   ├── templates/             # Dashboard, topology, history, and device CRUD templates
│   └── network.py             # Network ping and status detection module
├── network_health_monitor/    # Project settings, URLs, and WSGI/ASGI configuration
├── manage.py                  # Django management script
└── requirements.txt           # Project dependencies

##Local Setup & Installation

1. Clone the repository:

Bash
git clone [https://github.com/PatelParth2310/network_health_monitor.git](https://github.com/PatelParth2310/network_health_monitor.git)
cd network_health_monitor

2. Create and activate a virtual environment:

Bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

3. Install dependencies:

Bash
pip install -r requirements.txt

4. Configure Environment Variables:
Set up your database and SMTP email credentials in your environment (or .env file):

Code snippet
DJANGO_SECRET_KEY=your-secret-key
DB_NAME=network_monitor
DB_USER=root
DB_PASSWORD=your-db-password
DB_HOST=localhost
DB_PORT=3306
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

5. Run migrations and start the server:

Bash
python manage.py migrate
python manage.py runserver
Open http://127.0.0.1:8000/ in your browser to access the dashboard.

Author
**Parth Shaileshkumar Patel**
  --> GitHub: @PatelParth2310
  --> LinkedIn:https://www.linkedin.com/in/parthpatel2310/
