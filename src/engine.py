"""
src/engine.py - Rule evaluation engine

Provides:
- RuleEngine: Applies rules to emails
"""

from src.models import Rule, Email
from src.connector import MockConnector
from typing import List, Dict


class RuleEngine:
    """Evaluates and applies rules to emails."""
    
    def __init__(self, connector: MockConnector):
        self.connector = connector
        self.rules: List[Rule] = []
        
    def add_rules(self, rules: List[Rule]):
        """Add rules to the engine."""
        self.rules.extend(rules)
        
    def apply_all(self, email: Email) -> List[str]:
        """Apply all rules to a single email."""
        actions_taken = []
        for rule in self.rules:
            result = rule.apply(email, self.connector)
            if result:
                actions_taken.extend(result)
        return actions_taken

    def apply_all_to_emails(self, emails: List[Email]) -> Dict[str, List[str]]:
        """Apply all rules to a list of emails."""
        results = {}
        for email in emails:
            actions = self.apply_all(email)
            if actions:
                results[email.subject] = actions
        return results
        
    def apply_rules(self, rules: List[Rule]) -> Dict[str, List[str]]:
        """
        Apply a list of rules to all emails in the inbox.
        Returns a dictionary mapping email subjects to actions taken.
        """
        # This method seems to be a legacy or alternative entry point
        # We can implement it using the new methods
        temp_engine = RuleEngine(self.connector)
        temp_engine.add_rules(rules)
        return temp_engine.apply_all_to_emails(self.connector.get_inbox())
