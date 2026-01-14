"""
src/connector.py - Email connectors (Mock and Real IMAP)

Provides:
- MockConnector: In-memory email storage
- RealImapConnector: Real IMAP integration
"""

import os
import imaplib
import email
from email.header import decode_header
from dataclasses import dataclass
from src.models import Email
from typing import List, Dict, Optional


@dataclass
class ImapConfig:
    host: str
    port: int = 993
    username: str = ""
    password: str = ""
    mailbox: str = "INBOX"

    @classmethod
    def from_env(cls) -> "ImapConfig":
        return cls(
            host=os.getenv("EMAIL_IMAP_HOST", "imap.gmail.com"),
            port=int(os.getenv("EMAIL_IMAP_PORT", "993")),
            username=os.getenv("EMAIL_USERNAME", ""),
            password=os.getenv("EMAIL_PASSWORD", ""),
            mailbox=os.getenv("EMAIL_MAILBOX", "INBOX"),
        )


class RealImapConnector:
    """Real IMAP email backend."""
    
    def __init__(self, config: Optional[ImapConfig] = None):
        self.config = config or ImapConfig.from_env()
        self.conn: Optional[imaplib.IMAP4_SSL] = None

    def connect(self) -> None:
        """Connect to IMAP server."""
        print(f"Connecting to {self.config.host} as {self.config.username}...")
        self.conn = imaplib.IMAP4_SSL(self.config.host, self.config.port)
        self.conn.login(self.config.username, self.config.password)
        self.conn.select(self.config.mailbox)

    def close(self) -> None:
        """Close connection."""
        if self.conn is not None:
            try:
                self.conn.close()
            except Exception:
                pass
            self.conn.logout()
            self.conn = None

    def _decode_header(self, raw):
        """Decode email header."""
        if not raw:
            return ""
        parts = decode_header(raw)
        decoded = []
        for text, enc in parts:
            if isinstance(text, bytes):
                decoded.append(text.decode(enc or "utf-8", errors="ignore"))
            else:
                decoded.append(str(text))
        return "".join(decoded)

    def fetch_recent(self, limit: int = 20) -> List[Email]:
        """Fetch recent emails."""
        if self.conn is None:
            self.connect()

        status, data = self.conn.search(None, "ALL")
        if status != "OK":
            return []

        ids = data[0].split()
        ids = ids[-limit:]

        emails: List[Email] = []
        for msg_id in ids:
            decoded_id = msg_id.decode()
            status, msg_data = self.conn.fetch(decoded_id, "(RFC822)")
            if status != "OK":
                continue

            raw_msg = msg_data[0][1]
            msg = email.message_from_bytes(raw_msg)

            sender = self._decode_header(msg.get("From", ""))
            subject = self._decode_header(msg.get("Subject", ""))
            
            # Simple body extraction (text/plain only for now)
            body = ""
            has_attachment = False
            
            if msg.is_multipart():
                for part in msg.walk():
                    content_disp = part.get("Content-Disposition", "")
                    if "attachment" in content_disp.lower():
                        has_attachment = True
                    
                    if part.get_content_type() == "text/plain" and not body:
                        try:
                            body = part.get_payload(decode=True).decode()
                        except:
                            pass
            else:
                try:
                    body = msg.get_payload(decode=True).decode()
                except:
                    pass

            emails.append(
                Email(
                    sender=sender,
                    subject=subject,
                    body=body[:100],
                    has_attachment=has_attachment,
                    msg_id=decoded_id,  # Store decoded message ID
                    folder="inbox"
                )
            )

        return emails

    def get_all_emails(self) -> List[Email]:
        """Return all emails (alias for fetch_recent for now)."""
        return self.fetch_recent(limit=20)
        
    def get_inbox(self) -> List[Email]:
        """Return emails in inbox."""
        return self.get_all_emails()

    def ensure_connected(self):
        """Ensure IMAP connection is established and selected"""
        if self.conn is None:
            self.connect()
        
        # Check if connection is still alive
        try:
            status, _ = self.conn.noop()
            if status != 'OK':
                self.close()
                self.connect()
        except Exception:
            self.close()
            self.connect()
        
        return self.conn is not None

    def star_email(self, msg_id: str):
        """Star email - Gmail compatible version"""
        self.ensure_connected()
        # Gmail uses \Flagged for starred emails, not \Starred
        status, data = self.conn.store(msg_id, '+FLAGS', '(\\Flagged)')
        if status != 'OK':
            raise Exception(f"Star failed: {status} {data}")
        return True

    def add_label(self, msg_id: str, label: str):
        """Add label - Gmail compatible version"""
        self.ensure_connected()
        # Gmail requires quotes around labels and proper formatting
        status, data = self.conn.store(msg_id, '+X-GM-LABELS', f'"{label}"')
        if status != 'OK':
            raise Exception(f"Label '{label}' failed: {status} {data}")
        return True

    def move_email(self, msg_id: str, folder: str):
        """Move email - Gmail compatible version"""
        self.ensure_connected()
        
        # Gmail folders need to be properly formatted
        # Try different folder formats if first attempt fails
        folders_to_try = [
            folder,
            f'"{folder}"',
            f'[Gmail]/{folder}',
            f'[Gmail]/"{folder}"'
        ]
        
        for target_folder in folders_to_try:
            try:
                status, data = self.conn.copy(msg_id, target_folder)
                if status == 'OK':
                    # Mark original for deletion
                    status, data = self.conn.store(msg_id, '+FLAGS', '(\\Deleted)')
                    if status != 'OK':
                        continue
                        
                    # Expunge to permanently delete
                    status, data = self.conn.expunge()
                    if status == 'OK':
                        return True
            except Exception as e:
                continue
        
        raise Exception(f"All folder formats failed for {folder}")

    def archive_email(self, msg_id: str):
        """Archive email - Gmail compatible version"""
        self.ensure_connected()
        # Gmail archive moves to "[Gmail]/All Mail"
        status, data = self.conn.copy(msg_id, '"[Gmail]/All Mail"')
        if status != 'OK':
            raise Exception(f"Archive copy failed: {status} {data}")
        
        status, data = self.conn.store(msg_id, '+FLAGS', '(\\Deleted)')
        if status != 'OK':
            raise Exception(f"Archive mark delete failed: {status} {data}")
        
        status, data = self.conn.expunge()
        if status != 'OK':
            raise Exception(f"Archive expunge failed: {status} {data}")
        return True

    def delete_email(self, msg_id: str):
        """Delete email (mark as deleted and expunge)"""
        self.ensure_connected()
        status, data = self.conn.store(msg_id, '+FLAGS', '\\Deleted')
        if status != 'OK':
            raise Exception(f"Mark for deletion failed: {status} {data}")
        
        status, data = self.conn.expunge()
        if status != 'OK':
            raise Exception(f"Expunge failed: {status} {data}")
        return True


class MockConnector:
    """Mock email backend for testing."""
    
    def __init__(self):
        self.emails: List[Email] = []
        self._populate_mock_data()
        
    def _populate_mock_data(self):
        """Add sample emails for testing."""
        self.emails = [
            Email(
                sender="boss@company.com",
                subject="Urgent: Q3 Report",
                body="Please send the report by 5pm.",
                has_attachment=False,
                msg_id="1",  # Mock message ID
                folder="inbox"
            ),
            Email(
                sender="newsletter@tech.com",
                subject="Weekly Tech Digest",
                body="Here are the top stories...",
                has_attachment=False,
                msg_id="2",
                folder="inbox"
            ),
            Email(
                sender="hr@company.com",
                subject="Policy Update",
                body="Please review the attached policy.",
                has_attachment=True,
                msg_id="3",
                folder="inbox"
            ),
            Email(
                sender="marketing@promo.com",
                subject="Big Sale! 50% Off",
                body="Don't miss out!",
                has_attachment=False,
                msg_id="4",
                folder="inbox"
            ),
            Email(
                sender="security@company.com",
                subject="Verify your account",
                body="Click here to verify.",
                has_attachment=False,
                msg_id="5",
                folder="inbox"
            )
        ]
        
    def get_all_emails(self) -> List[Email]:
        """Return all emails."""
        return self.emails
        
    def get_inbox(self) -> List[Email]:
        """Return emails in inbox."""
        return [e for e in self.emails if e.folder == "inbox"]