# DeployVigil

DeployVigil is a Python-based infrastructure health monitoring tool designed to automate pre-deployment server validation.

Instead of manually SSHing into multiple servers and checking disk usage, memory availability, system load, and service status, DeployVigil automatically collects this information from remote Linux servers and generates a consolidated HTML report that can be emailed to stakeholders.

---

## Problem Statement

Before deploying applications to test or staging environments, engineers often need to verify:

* Available disk space
* Memory availability
* Server load
* JBoss status
* PostgreSQL status
* HTTPD status

Traditionally, this requires logging into each server manually and running multiple commands.

DeployVigil automates this process and provides a single report showing the health status of all configured servers.

---

## Features

* Multi-server monitoring
* SSH-based remote execution
* YAML-driven server configuration
* Disk utilization reporting
* Memory availability reporting
* Service health monitoring
* JBoss process validation
* PostgreSQL status validation
* HTTPD status validation
* HTML report generation
* Email notifications
* Structured logging
* Modular project architecture

---
## Project Structure

```text
DeployVigil
├── checks
│   ├── disk.py
│   ├── load.py
│   ├── memory.py
│   └── service.py
│
├── config
│   └── servers.yaml
│
├── reports
│   ├── email_sender.py
│   └── report_generator.py
│
├── utils
│   ├── config_loader.py
│   ├── logger.py
│   └── ssh_client.py
│
├── logs
│   └── deployvigil.log
│
├── screenshots
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```
---
## Architecture

```text
servers.yaml
      │
      ▼
config_loader.py
      │
      ▼
main.py
      │
      ▼
SSH Connection
      │
      ▼
Health Checks
 ├── Disk
 ├── Memory
 └── Services
      │
      ▼
Report Generator
      │
      ▼
HTML Report
      │
      ▼
Email Notification
```
---

## Technologies Used

* Python 3.x
* Paramiko
* PyYAML
* SMTP
* HTML/CSS
* Linux System Commands

---

## Installation

Clone the repository:

---bash commands
git clone <repository-url>
cd Deployvigil

Create virtual environment:

---bash commands
python -m venv .venv

Activate virtual environment:

Windows:

---bash commands
.venv\Scripts\activate

Linux:

---bash commands
source .venv/bin/activate

Install dependencies:

---bash commands
pip install -r requirements.txt

---

## Configuration

Edit:

```text
config/servers.yaml
```

Example:

```yaml
servers:
  - name: app-server-1
    host: 
    username: deployuser
    password: password

  - name: db-server-1
    host: 
    username: postgres
    password: password

email:
   sender_email: deplouser1@xyz.com
   smtp_password: 123@djagd
   receiver_email: deploteam@xyz.com
   smtp_server: 
   smtp_port: 
```

---

## Usage

Run the application:

```bash
python main.py
```

Deployvigil will:

1. Load server configuration
2. Connect to each server via SSH
3. Collect health metrics
4. Validate services
5. Generate HTML report
6. Send email notification
7. Write execution logs

---

## Sample Report

For each server, DeployVigil displays:

* Server Name
* IP Address
* Disk Utilization
* Available Memory
* JBoss Status
* PostgreSQL Status
* HTTPD Status
* Overall Health Status

Example:

```text
app-server-1

Disk Utilized: 18%
Memory Available: 10Gi

JBoss: Running
HTTPD: Active

Status: HEALTHY
```

---

## Logging

Logs are stored in:

```text
logs/deployvigil.log
```

Example:

```text
2025-06-10 09:30:12 INFO DeployVigil Started
2025-06-10 09:30:14 INFO Connecting to app-server-1
2025-06-10 09:30:17 INFO Report generated successfully
2025-06-10 09:30:19 INFO Email sent successfully
```

---

## Future Enhancements

* CPU utilization reporting
* Load average monitoring
* Port availability checks
* Scheduled execution (Cron/Task Scheduler)
* Slack notifications
* Teams integration
* Dashboard UI
* Historical report storage
* Trend analysis
* Auto-remediation capabilities

---

## Business Value

DeployVigil reduces manual effort involved in pre-deployment validation by providing a centralized view of infrastructure health across multiple servers.

Benefits:

* Faster deployment readiness checks
* Reduced manual SSH activity
* Improved visibility
* Standardized health reporting
* Early detection of service issues

---

## Author

Vignesh S

Infrastructure Automation Project
DeployVigil - Automated Deployment Readiness Monitoring Tool
