"""
src/models.py - Data models for Email Automation Agent

Defines:
- Email: Represents an email with sender, subject, body, attachment status
- Condition: Abstract base for boolean conditions
- Action: Abstract base for email actions
- Rule: Combines conditions and actions
"""

from dataclasses import dataclass, field
from typing import List, Optional, Callable, TYPE_CHECKING
from abc import ABC, abstractmethod
import re

if TYPE_CHECKING:
    from src.connector import RealImapConnector  # For type checking only


@dataclass
class Email:
    """Represents an email message."""
    sender: str
    subject: str
    body: str = ""
    has_attachment: bool = False
    msg_id: Optional[str] = None 
    labels: List[str] = field(default_factory=list)
    folder: str = "inbox"
    
    def __repr__(self) -> str:
        return f"Email(from={self.sender}, subject={self.subject[:30]}...)"


# ===== CONDITIONS =====

class Condition(ABC):
    """Abstract base class for all conditions."""
    
    @abstractmethod
    def evaluate(self, email: Email) -> bool:
        """Evaluate the condition against an email."""
        pass
    
    @abstractmethod
    def __repr__(self) -> str:
        pass


@dataclass
class SenderCondition(Condition):
    """Check sender field against operator and value."""
    operator: str  # 'is', 'contains', 'starts_with', 'ends_with'
    value: str
    
    def evaluate(self, email: Email) -> bool:
        sender = email.sender.lower()
        value = self.value.lower()
        
        if self.operator == 'is':
            return sender == value
        elif self.operator == 'contains':
            return value in sender
        elif self.operator == 'starts_with':
            return sender.startswith(value)
        elif self.operator == 'ends_with':
            return sender.endswith(value)
        return False
    
    def __repr__(self) -> str:
        return f"SenderCondition(sender {self.operator} \"{self.value}\")"


@dataclass
class SubjectCondition(Condition):
    """Check subject field against operator and value."""
    operator: str
    value: str
    
    def evaluate(self, email: Email) -> bool:
        subject = email.subject.lower()
        value = self.value.lower()
        
        if self.operator == 'is':
            return subject == value
        elif self.operator == 'contains':
            return value in subject
        elif self.operator == 'starts_with':
            return subject.startswith(value)
        elif self.operator == 'ends_with':
            return subject.endswith(value)
        return False
    
    def __repr__(self) -> str:
        return f"SubjectCondition(subject {self.operator} \"{self.value}\")"


@dataclass
class HasAttachmentCondition(Condition):
    """Check if email has attachment."""
    
    def evaluate(self, email: Email) -> bool:
        return email.has_attachment
    
    def __repr__(self) -> str:
        return "HasAttachmentCondition()"


@dataclass
class AndCondition(Condition):
    """Logical AND of two conditions."""
    left: Condition
    right: Condition
    
    def evaluate(self, email: Email) -> bool:
        return self.left.evaluate(email) and self.right.evaluate(email)
    
    def __repr__(self) -> str:
        return f"({self.left} AND {self.right})"


@dataclass
class OrCondition(Condition):
    """Logical OR of two conditions."""
    left: Condition
    right: Condition
    
    def evaluate(self, email: Email) -> bool:
        return self.left.evaluate(email) or self.right.evaluate(email)
    
    def __repr__(self) -> str:
        return f"({self.left} OR {self.right})"


@dataclass
class NotCondition(Condition):
    """Logical NOT of a condition."""
    condition: Condition
    
    def evaluate(self, email: Email) -> bool:
        return not self.condition.evaluate(email)
    
    def __repr__(self) -> str:
        return f"NOT {self.condition}"


# ===== ACTIONS =====

class Action(ABC):
    """Abstract base class for all actions."""
    
    @abstractmethod
    def execute(self, email: Email, connector) -> str:
        """Execute the action. Return a string description."""
        pass
    
    @abstractmethod
    def __repr__(self) -> str:
        pass


@dataclass
class TagAction(Action):
    """Add a label/tag to the email."""
    tag: str
    
    def execute(self, email: Email, connector) -> str:
        add_label = getattr(connector, "add_label", None)
        if callable(add_label) and email.msg_id is not None:
            try:
                add_label(email.msg_id, self.tag)
                return f"Tagged: {self.tag}"
            except Exception:
                pass
        if self.tag not in email.labels:
            email.labels.append(self.tag)
        return f"Tagged: {self.tag}"
    
    def __repr__(self) -> str:
        return f"TagAction({self.tag})"


@dataclass
class MoveAction(Action):
    """Move email to a folder."""
    folder: str
    
    def execute(self, email: Email, connector) -> str:
        move = getattr(connector, "move_email", None)
        if callable(move) and email.msg_id is not None:
            try:
                move(email.msg_id, self.folder)
                return f"Moved to: {self.folder}"
            except Exception:
                pass
        email.folder = self.folder
        return f"Moved to: {self.folder}"
    
    def __repr__(self) -> str:
        return f"MoveAction({self.folder})"


@dataclass
class DeleteAction(Action):
    """Delete the email."""
    
    def execute(self, email: Email, connector) -> str:
        delete = getattr(connector, "delete_email", None)
        if callable(delete) and email.msg_id is not None:
            try:
                delete(email.msg_id)
                return "Deleted"
            except Exception:
                pass
        email.folder = "trash"
        return "Deleted"
    
    def __repr__(self) -> str:
        return "DeleteAction()"


@dataclass
class ArchiveAction(Action):
    """Archive the email."""
    
    def execute(self, email: Email, connector) -> str:
        archive = getattr(connector, "archive_email", None)
        if callable(archive) and email.msg_id is not None:
            try:
                archive(email.msg_id)
                return "Archived"
            except Exception:
                pass
        email.folder = "archive"
        return "Archived"
    
    def __repr__(self) -> str:
        return "ArchiveAction()"


@dataclass
class StarAction(Action):
    """Star/favorite the email."""
    
    def execute(self, email: Email, connector) -> str:
        if not hasattr(connector, "star_email") or email.msg_id is None:
            return "Star action not supported"
        try:
            connector.star_email(email.msg_id)
            return "Starred"
        except Exception as e:
            print(f"[ERROR] Star failed: {str(e)}")
            raise  # Re-raise to see full error in console
        star = getattr(connector, "star_email", None)
        if callable(star) and email.msg_id is not None:
            try:
                star(email.msg_id)
                return "Starred"
            except Exception:
                pass
        if "starred" not in email.labels:
            email.labels.append("starred")
        return "Starred"
    
    def __repr__(self) -> str:
        return "StarAction()"


# ===== RULE =====

@dataclass
class Rule:
    """A rule combines a condition and a list of actions."""
    condition: Condition
    actions: List[Action]
    
    def apply(self, email: Email, connector) -> List[str]:
        """Apply the rule to an email if condition is true."""
        if not self.condition.evaluate(email):
            return []
        
        results = []
        for action in self.actions:
            result = action.execute(email, connector)
            results.append(result)
        
        return results
    
    def __repr__(self) -> str:
        action_str = ", ".join(str(a) for a in self.actions)
        return f"Rule(IF {self.condition} THEN {action_str})"