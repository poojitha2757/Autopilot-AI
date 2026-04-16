from tools.base import BaseTool
import smtplib
from email.mime.text import MIMEText
import os

class EmailTool(BaseTool):

    name = "send_email"

    def run(self, data):

        sender_email = os.getenv("EMAIL_USER")
        sender_password = os.getenv("EMAIL_PASS")
        receiver_email = os.getenv("RECEIVER_EMAIL")

        subject = "AutoPilot AI Report"
        body = str(data)

        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = sender_email
        msg["To"] = receiver_email

        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, receiver_email, msg.as_string())
            server.quit()

            return {
                "status": "Email sent successfully",
                "to": receiver_email
            }

        except Exception as e:
            return {
                "status": "Email failed",
                "error": str(e)
            }