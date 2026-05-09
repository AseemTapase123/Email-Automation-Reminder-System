import pandas as pd
import smtplib
import schedule
import time
import os
import logging
from datetime import datetime
from email.message import EmailMessage
from dotenv import load_dotenv

# 1. SETUP LOGGING
logging.basicConfig(
    filename='logs/execution.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

load_dotenv() # Load credentials from .env

# 2. CONFIGURATION
DRY_RUN = True  # Set to False to send real emails
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

def send_email(recipient_email, subject, body):
    if DRY_RUN:
        print(f"[DRY-RUN] Would send email to: {recipient_email}")
        return True
    
    try:
        msg = EmailMessage()
        msg.set_content(body)
        msg['Subject'] = subject
        msg['From'] = EMAIL_USER
        msg['To'] = recipient_email

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(EMAIL_USER, EMAIL_PASS)
            smtp.send_message(msg)
        return True
    except Exception as e:
        logging.error(f"Failed to send to {recipient_email}: {e}")
        return False

def job():
    print(f"\n--- Running Automation Task: {datetime.now()} ---")
    contacts = pd.read_csv('data/contacts.csv')
    reminders = pd.read_csv('data/reminders.csv')
    
    report_data = []

    for index, row in reminders.iterrows():
        # Simple Logic: If reminder date is today
        if row['date'] == datetime.now().strftime('%Y-%m-%d'):
            user = contacts[contacts['id'] == row['user_id']].iloc[0]
            
            subject = f"Reminder: {row['task_name']}"
            message = f"Hi {user['name']},\n\nThis is a reminder for: {row['task_name']}."
            
            success = send_email(user['email'], subject, message)
            
            report_data.append({
                'name': user['name'],
                'email': user['email'],
                'task': row['task_name'],
                'status': 'Sent' if success else 'Failed',
                'timestamp': datetime.now()
            })

    # Save Report
    if report_data:
        pd.DataFrame(report_data).to_csv('outputs/final_report.csv', index=False)
        print("Report Generated in /outputs")

# 3. SCHEDULER
schedule.every().day.at("09:00").do(job)

if __name__ == "__main__":
    print("Email Automation System Started...")
    # For testing, run once immediately
    job()
    
    while True:
        schedule.run_pending()
        time.sleep(60)