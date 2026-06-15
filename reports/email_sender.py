import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from utils.logger import setup_logger
from datetime import datetime

def send_email(sender_email,smtp_password,receiver_email,smtp_server,smtp_port,html_report,):
    message = MIMEMultipart("alternative")
    today = datetime.now().strftime("%Y-%m-%d")
    message["Subject"] = f"Test Machines Health Report - [{today}]"
    message["From"] = sender_email
    message["To"] = receiver_email
    html_part = MIMEText(html_report, "html")
    message.attach(html_part)
    server = smtplib.SMTP(smtp_server,smtp_port)
    server.starttls()
    server.login(sender_email,smtp_password)
    server.sendmail(sender_email,receiver_email,message.as_string())
    server.quit()
    logger = setup_logger();
    logger.info("Email sent successfully!")