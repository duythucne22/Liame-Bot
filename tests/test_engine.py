"""
tests/test_engine.py - Tests for rule engine

Test coverage:
- Condition evaluation
- Action execution
- Rule application
- Rule engine with multiple rules
"""

import pytest
from src.models import (
    Email, Rule,
    SenderCondition, SubjectCondition, HasAttachmentCondition,
    AndCondition, NotCondition,
    TagAction, MoveAction, DeleteAction
)
from src.engine import RuleEngine
from src.connector import MockConnector


class TestConditionEvaluation:
    """Test condition evaluation logic."""
    
    def test_sender_is(self):
        """Test sender IS operator."""
        cond = SenderCondition('is', 'boss@company.com')
        email = Email(sender='boss@company.com', subject='Test')
        
        assert cond.evaluate(email) is True
    
    def test_sender_contains(self):
        """Test sender CONTAINS operator."""
        cond = SenderCondition('contains', 'boss')
        email = Email(sender='boss@company.com', subject='Test')
        
        assert cond.evaluate(email) is True
    
    def test_subject_contains(self):
        """Test subject CONTAINS operator."""
        cond = SubjectCondition('contains', 'urgent')
        email = Email(sender='test@x.com', subject='Urgent Issue')
        
        assert cond.evaluate(email) is True
    
    def test_has_attachment(self):
        """Test HAS ATTACHMENT condition."""
        cond = HasAttachmentCondition()
        
        email_with = Email(sender='x@y.com', subject='X', has_attachment=True)
        email_without = Email(sender='x@y.com', subject='X', has_attachment=False)
        
        assert cond.evaluate(email_with) is True
        assert cond.evaluate(email_without) is False
    
    def test_and_condition(self):
        """Test AND condition."""
        cond1 = SenderCondition('contains', 'boss')
        cond2 = SubjectCondition('contains', 'urgent')
        and_cond = AndCondition(cond1, cond2)
        
        email_match = Email(sender='boss@x.com', subject='Urgent')
        email_no_match = Email(sender='other@x.com', subject='Urgent')
        
        assert and_cond.evaluate(email_match) is True
        assert and_cond.evaluate(email_no_match) is False
    
    def test_not_condition(self):
        """Test NOT condition."""
        cond = SenderCondition('is', 'spam')
        not_cond = NotCondition(cond)
        
        email_spam = Email(sender='spam', subject='X')
        email_clean = Email(sender='clean@x.com', subject='X')
        
        assert not_cond.evaluate(email_spam) is False
        assert not_cond.evaluate(email_clean) is True


class TestActionExecution:
    """Test action execution."""
    
    def test_tag_action(self):
        """Test TAG action."""
        action = TagAction('priority')
        email = Email(sender='x@y.com', subject='X')
        connector = MockConnector()
        
        result = action.execute(email, connector)
        
        assert 'priority' in email.labels
        assert 'Tagged' in result
    
    def test_move_action(self):
        """Test MOVE action."""
        action = MoveAction('archive')
        email = Email(sender='x@y.com', subject='X', folder='inbox')
        connector = MockConnector()
        
        result = action.execute(email, connector)
        
        assert email.folder == 'archive'
        assert 'Moved' in result
    
    def test_delete_action(self):
        """Test DELETE action."""
        action = DeleteAction()
        email = Email(sender='x@y.com', subject='X', folder='inbox')
        connector = MockConnector()
        
        result = action.execute(email, connector)
        
        assert email.folder == 'trash'


class TestRuleApplication:
    """Test rule application."""
    
    def test_rule_applies_when_condition_true(self):
        """Test rule applies actions when condition is true."""
        cond = SenderCondition('is', 'boss@company.com')
        actions = [TagAction('priority'), MoveAction('vip')]
        rule = Rule(cond, actions)
        
        email = Email(sender='boss@company.com', subject='Review')
        connector = MockConnector()
        
        results = rule.apply(email, connector)
        
        assert len(results) == 2
        assert 'priority' in email.labels
        assert email.folder == 'vip'
    
    def test_rule_skips_when_condition_false(self):
        """Test rule skips actions when condition is false."""
        cond = SenderCondition('is', 'boss@company.com')
        actions = [TagAction('priority')]
        rule = Rule(cond, actions)
        
        email = Email(sender='other@company.com', subject='Review')
        connector = MockConnector()
        
        results = rule.apply(email, connector)
        
        assert len(results) == 0
        assert 'priority' not in email.labels


class TestRuleEngine:
    """Test rule engine."""
    
    def test_engine_apply_all(self):
        """Test engine applies all rules."""
        connector = MockConnector()
        engine = RuleEngine(connector)
        
        rule1 = Rule(SenderCondition('contains', 'boss'), [TagAction('work')])
        rule2 = Rule(SubjectCondition('contains', 'urgent'), [TagAction('urgent')])
        
        engine.add_rules([rule1, rule2])
        
        email = Email(sender='boss@company.com', subject='Urgent Task')
        results = engine.apply_all(email)
        
        assert len(results) == 2
        assert 'work' in email.labels
        assert 'urgent' in email.labels
    
    def test_engine_multiple_emails(self):
        """Test engine applies rules to multiple emails."""
        connector = MockConnector()
        engine = RuleEngine(connector)
        
        rule = Rule(SenderCondition('contains', 'boss'), [TagAction('priority')])
        engine.add_rules([rule])
        
        emails = [
            Email(sender='boss@x.com', subject='X'),
            Email(sender='other@x.com', subject='Y'),
        ]
        
        results = engine.apply_all_to_emails(emails)
        
        assert len(results) == 1
        assert 'priority' in emails[0].labels
        assert 'priority' not in emails[1].labels


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
