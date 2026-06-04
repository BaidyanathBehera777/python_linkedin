import smtplib
import os
from email.message import EmailMessage


sender_email = "babulbehera746@gmail.com"
app_password = os.environ.get("GMAIL_APP_PASSWORD")

if not app_password:
    raise ValueError("Please set GMAIL_APP_PASSWORD before running this script.")

app_password = app_password.replace(" ", "")

to_emails = [
    "garv@delphic.in",
    "divya_rawat@hcltech.com",
    "vaishnavi.kulkarni@programming.com",
    "swathi.b@systemcorp.in",
    "neha.sharma@testingxperts.com",
]

bcc_email = "placementgrowskillit@gmail.com"

resume_path = r"C:\Users\USER\Downloads\Baidyanath_Behera_QA_4.4.pdf"

mail_body = """
Dear Hiring Team,

I hope you are doing well.

I am applying for Automation Testing opportunities matching my profile. I have 4+ years of experience in Software Testing, with strong hands-on experience in Manual Testing, Automation Testing, Functional Testing, Regression Testing, Smoke Testing, Sanity Testing, and defect tracking.

My experience includes understanding business requirements, preparing test scenarios and test cases, executing test scripts, identifying defects, reporting bugs, retesting fixed issues, and working closely with development and business teams to ensure quality delivery.

I also have practical experience in automation testing using Selenium with Python, along with knowledge of web application testing, test data preparation, requirement analysis, and end-to-end testing activities. I am comfortable working in Agile environments and coordinating with teams for sprint-based testing deliverables.

I am actively looking for a suitable Automation Testing role where I can contribute my testing knowledge, automation skills, and quality-focused approach. Please find my resume attached for your reference.

I would appreciate it if you could consider my profile for any relevant openings in your organization.

Thank you for your time and consideration.

Regards,
Baidyanath Behera
8249602382
"""

with open(resume_path, "rb") as file:
    resume_data = file.read()

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(sender_email, app_password)

    for receiver_email in to_emails:
        msg = EmailMessage()
        msg["Subject"] = "Application for Automation Testing Role - 4+ Years Experience"
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Bcc"] = bcc_email
        msg.set_content(mail_body)

        msg.add_attachment(
            resume_data,
            maintype="application",
            subtype="pdf",
            filename="Baidyanath_Behera_QA_4.4.pdf",
        )

        smtp.send_message(msg)
        print(f"Mail sent to {receiver_email}")

print("All mails sent successfully")
