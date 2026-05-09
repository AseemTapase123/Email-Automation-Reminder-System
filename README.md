# Email Automation & Reminder System 📧

## 📌 Project Overview
An industry-oriented Python automation tool designed to manage bulk communication and time-sensitive reminders. This system automates the workflow of reading contact data, personalizing messages based on templates, scheduling delivery, and generating execution reports.

This project serves as a **Proof of Work** for roles in **Data Engineering, Python Development, and Business Operations Automation**. It simulates a real-world enterprise notification system using local datasets and secure SMTP protocols.

### 💼 Business Use Cases
*   **HR Operations:** Automating candidate interview reminders.
*   **Finance/Admin:** Sending automated payment or invoice alerts.
*   **Sales/Marketing:** Personalized event/webinar follow-ups and lead nurturing.

## 🛠️ Tech Stack
*   **Language:** Python 3.9+
*   **Data Handling:** Pandas (CSV parsing and execution report generation)
*   **Frontend Dashboard:** Streamlit (UI for monitoring and manual triggers)
*   **Protocol:** SMTPLIB (SSL/TLS encrypted email transmission)
*   **Scheduling:** `schedule` library for task orchestration
*   **Security:** `python-dotenv` for secure credential management

## 📊 System Gallery

### 🖥️ User Dashboard & Data Management
The Streamlit dashboard allows non-technical users to preview contact lists and scheduled reminders before triggering the automation pipeline.
![Data Preview](images/dashboard_data_preview.png)

### 🚀 Automation Execution & Tracking
Upon execution, the system processes the queue, filters for today's tasks, and generates real-time metrics and an audit trail.
![Automation Results](images/automation_results.png)

## 🏗️ System Architecture
1. **Data Ingestion:** Reads `contacts.csv` (user details) and `reminders.csv` (event dates).
2. **Logic Engine:** Filters for tasks where the scheduled date matches the current system date.
3. **Template Engine:** Dynamically injects user data (Name, Role, Task) into personalized email templates.
4. **Transmission:** Securely connects to SMTP gateways to deliver messages.
5. **Reporting:** Records every success/failure with high-precision timestamps in `logs/` and `outputs/`.

## 🚀 Setup & Installation
1. **Clone the repo:**
   ```bash
   git clone [https://github.com/AseemTapase123/Email-Automation-Reminder-System.git](https://github.com/AseemTapase123/Email-Automation-Reminder-System)

## 🚀 Setup Virtual Environment
   ```bash
   python -m venv venv
.\venv\Scripts\activate   # Windows

##  Install Dependencies
    ```bash
    pip install -r requirements.txt

📂 Project Structure
    Email-Automation-Reminder-System/
├── data/               # Input CSVs (Contacts & Reminders)
├── templates/          # Email message templates
├── src/                # Core automation logic
├── outputs/            # Generated CSV reports
├── logs/               # Technical execution logs
├── images/             # Dashboard and result screenshots
├── app.py              # Streamlit UI
├── main.py             # Script entry point
└── requirements.txt    # Project dependencies

Developed by Aseem Tapase

Building scalable automation for modern business operations.