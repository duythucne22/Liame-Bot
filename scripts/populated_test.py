# scripts/populate_test.py

import imaplib
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
import smtplib
import time
import io
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()


def generate_test_emails():
    """
    Generate realistic test emails with diverse senders.
    Covers: boss, HR, vendor, security, newsletter, internal team, etc.
    """
    test_emails = [
        # === BOSS/MANAGEMENT ===
        {
            'from': 'john.smith@company.com',
            'subject': '🔴 URGENT: Q4 Financial Report Due by EOD',
            'body': '''Hi,

I need you to submit the Q4 financial report by 5 PM today.
Please include the budget forecast and variance analysis.
This is critical for the board meeting tomorrow.

Best regards,
John Smith
CEO, Acme Corp''',
            'has_attachment': True,
            'category': 'boss'
        },
        {
            'from': 'manager@company.com',
            'subject': '📋 Action Items from Today\'s Meeting',
            'body': '''Team,

Here are the action items from our sync today:

1. Dashboard migration (You) - Due Friday
2. API documentation (Sarah) - Due Wednesday
3. Performance review (HR) - Due Monday

Please update your status by EOD Thursday.

Thanks,
Mike''',
            'has_attachment': False,
            'category': 'manager'
        },
        
        # === HR / INTERNAL ===
        {
            'from': 'hr@company.com',
            'subject': '📢 Policy Update: 2026 Remote Work Guidelines',
            'body': '''Dear Team,

We are updating our remote work policy effective Jan 1, 2026.
Key changes:
- Maximum 2 remote days per week (was 3)
- In-office syncs on Wednesdays
- Equipment reimbursement for home office

Please acknowledge receipt of this policy.
See attached PDF for full details.''',
            'has_attachment': True,
            'category': 'hr'
        },
        {
            'from': 'benefits@company.com',
            'subject': '💼 Reminder: 2026 Benefits Enrollment Closes Dec 31',
            'body': '''Your 2026 health and wellness benefits must be elected by December 31.

Changes from 2025:
- New dental plan option with better coverage
- HSA contribution limits increased
- Gym reimbursement now up to $500/year

Log in to Benefits Portal to enroll.

Benefits Team''',
            'has_attachment': False,
            'category': 'hr'
        },
        
        # === SECURITY / ALERTS ===
        {
            'from': 'security@company.com',
            'subject': '🔐 SECURITY: Unusual Login Activity Detected',
            'body': '''Security Alert

We detected an unusual login to your account:
- Location: Ho Chi Minh City, Vietnam
- Device: Unknown
- Time: 2025-12-28 14:35 UTC

If this was not you, please:
1. Reset your password immediately
2. Contact security@company.com
3. Enable two-factor authentication

Security Team''',
            'has_attachment': False,
            'category': 'security'
        },
        
        # === VENDORS / INVOICES ===
        {
            'from': 'billing@cloudprovider.com',
            'subject': '💳 Invoice #INV-2025-12-4521 - AWS Services',
            'body': '''Invoice for Cloud Services

Invoice #: INV-2025-12-4521
Period: Dec 1-31, 2025
Amount: $2,847.50 USD
Due Date: Jan 15, 2026

Services:
- EC2 Instances: $1,200
- RDS Database: $900
- S3 Storage: $747.50

View invoice attached.
Pay online: https://billing.cloudprovider.com''',
            'has_attachment': True,
            'category': 'vendor'
        },
        {
            'from': 'orders@saasplatform.io',
            'subject': '✅ Subscription Renewed: Enterprise Plan',
            'body': '''Subscription Confirmation

Your SaaS Platform Enterprise subscription has been renewed.

Plan: Enterprise (Annual)
Amount Charged: $12,000 USD
Renewal Date: 2025-12-28
Next Renewal: 2026-12-28

Thank you for your continued business!

Account Team''',
            'has_attachment': False,
            'category': 'vendor'
        },
        
        # === NOTIFICATIONS / AUTOMATED ===
        {
            'from': 'notifications@github.com',
            'subject': '👁️ duythucne22/email-agent: 5 new issues',
            'body': '''Hi duythucne22,

5 new issues were opened on duythucne22/email-agent:

1. [Enhancement] Add support for custom email headers
2. [Bug] Parser fails on non-ASCII characters
3. [Feature Request] Bulk email operations
4. [Documentation] Update README with examples
5. [Question] How to extend with custom actions

View on GitHub: https://github.com/duythucne22/email-agent/issues''',
            'has_attachment': False,
            'category': 'notification'
        },
        {
            'from': 'noreply@newsletter.techweekly.com',
            'subject': '📰 Tech Weekly: AI Agents, Kubernetes, and Zero-Trust Security',
            'body': '''This Week in Tech:

1. OpenAI releases new reasoning model
   - Better at solving complex problems
   - Training cost reduced by 40%

2. Kubernetes 1.32 announcement
   - New storage improvements
   - Enhanced security policies

3. Zero-Trust Security Frameworks
   - Industry adoption growing
   - Best practices guide inside

Read more: techweekly.com/latest''',
            'has_attachment': False,
            'category': 'newsletter'
        },
        
        # === STUDENT / ACADEMIC (Context from your profile) ===
        {
            'from': 'professor.nguyen@hcmiu.edu.vn',
            'subject': '📚 [CS401] Assignment 4 Submission Deadline Extended to Jan 10',
            'body': '''Class,

Due to the holiday season, I\'m extending the Assignment 4 deadline to January 10, 2026.

Requirements:
- Implement binary search with analysis
- Include time complexity proof
- Submit on JIRA with documentation

Late submission policy still applies (10% per day).

See assignment on course portal.

Prof. Nguyen''',
            'has_attachment': True,
            'category': 'academic'
        },
        
        # === PROMOTIONAL / LOW PRIORITY ===
        {
            'from': 'deals@techstore.com',
            'subject': '🎉 YEAR-END SALE: 40% Off All Developer Tools',
            'body': '''Limited Time Offer!

Celebrate the new year with huge savings on developer tools:
- IDEs and Editors: 40% off
- Cloud Credits: Extra 500 credits free
- Dev Certifications: 30% off

Sale ends January 5, 2026.

Shop now: techstore.com/newyear''',
            'has_attachment': False,
            'category': 'promo'
        },
        
        # === WITH ATTACHMENTS ===
        {
            'from': 'finance@company.com',
            'subject': '📊 Monthly Financial Report - December 2025',
            'body': '''Attached is the December 2025 financial report.

Key Metrics:
- Revenue: $2.4M (↑15% YoY)
- Expenses: $1.8M (↑8% YoY)
- Net Income: $600K (↑28% YoY)

Full analysis in PDF.

Finance Team''',
            'has_attachment': True,
            'category': 'financial'
        },
    ]
    return test_emails


def create_simple_pdf():
    """Create a minimal valid PDF in memory."""
    pdf_content = b'''%PDF-1.4
1 0 obj
<< /Type /Catalog /Pages 2 0 R >>
endobj
2 0 obj
<< /Type /Pages /Kids [3 0 R] /Count 1 >>
endobj
3 0 obj
<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> >> >> >>
endobj
4 0 obj
<< /Length 44 >>
stream
BT
/F1 12 Tf
50 700 Td
(Test Document) Tj
ET
endstream
endobj
xref
0 5
0000000000 65535 f
0000000009 00000 n
0000000058 00000 n
0000000115 00000 n
0000000260 00000 n
trailer
<< /Size 5 /Root 1 0 R >>
startxref
353
%%EOF
'''
    return pdf_content


def send_test_emails(
    smtp_server: str,
    smtp_port: int,
    sender_email: str,
    sender_password: str,
    target_email: str,
    verbose: bool = True
):
    """
    Send diverse test emails to target email.
    
    Args:
        smtp_server: SMTP server (e.g., 'smtp.gmail.com')
        smtp_port: SMTP port (e.g., 587 for TLS)
        sender_email: Gmail account sending tests (must allow "Less secure apps")
        sender_password: App password for sender Gmail
        target_email: Target email to receive tests (your thuchuynhq10@gmail.com)
        verbose: Print progress
    """
    
    if verbose:
        print(f"\n{'='*60}")
        print(f"  📧 TEST EMAIL POPULATION")
        print(f"{'='*60}")
        print(f"From (SMTP): {sender_email}")
        print(f"To (IMAP):  {target_email}")
        print(f"Server:     {smtp_server}:{smtp_port}")
        print(f"{'='*60}\n")
    
    test_emails = generate_test_emails()
    pdf_content = create_simple_pdf()
    
    try:
        server = smtplib.SMTP(smtp_server, smtp_port, timeout=10)
        server.starttls()
        server.login(sender_email, sender_password)
        
        for idx, email_data in enumerate(test_emails, 1):
            try:
                msg = MIMEMultipart()
                msg['From'] = email_data['from']
                msg['To'] = target_email
                msg['Subject'] = email_data['subject']
                msg['Date'] = (datetime.now() - timedelta(hours=idx)).strftime('%a, %d %b %Y %H:%M:%S +0000')
                
                # Add body
                msg.attach(MIMEText(email_data['body'], 'plain', 'utf-8'))
                
                # Add attachment if needed
                if email_data['has_attachment']:
                    attachment = MIMEApplication(pdf_content, _subtype="pdf")
                    attachment.add_header(
                        'Content-Disposition',
                        'attachment',
                        filename=f"document_{idx}.pdf"
                    )
                    msg.attach(attachment)
                
                # Send
                server.send_message(msg)
                
                category = email_data.get('category', 'other')
                status = "✓" if not email_data['has_attachment'] else "✓📎"
                if verbose:
                    print(f"{idx:2d}. {status} [{category:12s}] {email_data['subject'][:50]}")
                
                time.sleep(1)  # Avoid rate limiting
                
            except Exception as e:
                print(f"    ✗ Failed: {email_data['subject'][:30]} - {str(e)}")
        
        server.quit()
        
        if verbose:
            print(f"\n{'='*60}")
            print(f"  ✅ SUCCESS! {len(test_emails)} test emails sent")
            print(f"{'='*60}\n")
            print("📍 Next steps:")
            print(f"   1. Check {target_email} inbox in 30 seconds")
            print("   2. Run: python -m src.app query --real")
            print("   3. Try: 'show emails'")
            print("   4. Try: 'show unread emails from boss'")
            print()
        
        return True
        
    except smtplib.SMTPAuthenticationError:
        print("❌ ERROR: Authentication failed!")
        print("   For Gmail:")
        print("   1. Enable 2-Factor Authentication")
        print("   2. Generate App Password at https://myaccount.google.com/apppasswords")
        print("   3. Use the 16-char app password (no spaces)")
        return False
    except smtplib.SMTPException as e:
        print(f"❌ SMTP Error: {e}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    finally:
        try:
            server.quit()
        except:
            pass


if __name__ == "__main__":
    import sys
    
    # Load from environment or accept arguments
    smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.getenv('SMTP_PORT', '587'))
    sender_email = os.getenv('SMTP_SENDER_EMAIL') or os.getenv('SMTP_USERNAME')
    sender_password = os.getenv('SMTP_SENDER_PASSWORD') or os.getenv('SMTP_PASSWORD')
    target_email = os.getenv('TARGET_EMAIL')
    
    # Allow CLI overrides
    if len(sys.argv) > 1:
        sender_email = sys.argv[1]
    if len(sys.argv) > 2:
        sender_password = sys.argv[2]
    if len(sys.argv) > 3:
        target_email = sys.argv[3]
    
    # Validate
    if not all([sender_email, sender_password, target_email]):
        print("\n❌ Missing credentials!\n")
        print("Usage (Option 1 - Environment Variables):")
        print("  Set in .env:")
        print("    SMTP_SERVER=smtp.gmail.com")
        print("    SMTP_PORT=587")
        print("    SMTP_SENDER_EMAIL=your-sender@gmail.com")
        print("    SMTP_SENDER_PASSWORD=your_app_password")
        print("    TARGET_EMAIL=thuchuynhq10@gmail.com")
        print()
        print("  Then run: python scripts/populate_test_emails.py")
        print()
        print("Usage (Option 2 - Command Line):")
        print("  python scripts/populate_test_emails.py sender@gmail.com app_password target@gmail.com")
        print()
        sys.exit(1)
    
    success = send_test_emails(
        smtp_server=smtp_server,
        smtp_port=smtp_port,
        sender_email=sender_email,
        sender_password=sender_password,
        target_email=target_email,
        verbose=True
    )
    
    sys.exit(0 if success else 1)
