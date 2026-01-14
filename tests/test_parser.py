"""
tests/test_parser.py - Tests for grammar and parser

Test coverage:
- Simple conditions and actions
- Operator precedence (NOT > AND > OR)
- Complex nested conditions
- All action types
"""

import pytest
from src.parser import parse_rules, parse_query
from src.models import (
    Rule, SenderCondition, AndCondition, OrCondition, NotCondition,
    TagAction, MoveAction
)


class TestParserSimple:
    """Test simple rule parsing."""
    
    def test_simple_sender_rule(self):
        """Test: if sender is "boss" then tag "priority";"""
        text = 'if sender is "boss" then tag "priority";'
        rules = parse_rules(text)
        
        assert len(rules) == 1
        assert isinstance(rules[0], Rule)
        assert len(rules[0].actions) == 1
        assert isinstance(rules[0].actions[0], TagAction)
    
    def test_simple_subject_rule(self):
        """Test: if subject contains "urgent" then star;"""
        text = 'if subject contains "urgent" then star;'
        rules = parse_rules(text)
        
        assert len(rules) == 1
        assert isinstance(rules[0], Rule)
    
    def test_multiple_actions(self):
        """Test rule with multiple actions."""
        text = 'if sender is "boss" then tag "priority" and star;'
        rules = parse_rules(text)
        
        assert len(rules) == 1
        assert len(rules[0].actions) == 2
    
    def test_move_action(self):
        """Test MOVE TO action with atomic keywords."""
        text = 'if sender contains "newsletter" then move to "archived";'
        rules = parse_rules(text)
        
        assert len(rules) == 1
        assert isinstance(rules[0].actions[0], MoveAction)
        assert rules[0].actions[0].folder == "archived"


class TestParserPrecedence:
    """Test operator precedence (CRITICAL TEST)."""
    
    def test_precedence_not_and(self):
        """Test: NOT A AND B parses as (NOT A) AND B"""
        text = 'if not sender is "spam" and subject contains "urgent" then tag "x";'
        rules = parse_rules(text)
        
        assert len(rules) == 1
        # Condition should be AND, with NOT on left side
        condition = rules[0].condition
        assert isinstance(condition, AndCondition)
        assert isinstance(condition.left, NotCondition)
    
    def test_precedence_and_or(self):
        """Test: A AND B OR C parses as (A AND B) OR C"""
        text = 'if sender is "boss" and subject is "urgent" or subject is "review" then tag "x";'
        rules = parse_rules(text)
        
        assert len(rules) == 1
        condition = rules[0].condition
        # Should be OR with AND on left
        assert isinstance(condition, OrCondition)
        assert isinstance(condition.left, AndCondition)
    
    def test_precedence_complex(self):
        """Test: NOT (A AND B) with explicit parentheses"""
        text = 'if not (sender is "spam" and has attachment) then tag "check";'
        rules = parse_rules(text)
        
        assert len(rules) == 1
        condition = rules[0].condition
        assert isinstance(condition, NotCondition)


class TestParserWhitespace:
    """Test atomic keyword whitespace handling."""
    
    def test_move_to_single_space(self):
        """Test: move to "folder" with single space"""
        text = 'if sender is "x" then move to "folder";'
        rules = parse_rules(text)
        assert len(rules) == 1
    
    def test_move_to_multiple_spaces(self):
        """Test: move  to  "folder" with multiple spaces"""
        text = 'if sender is "x" then move  to  "folder";'
        rules = parse_rules(text)
        assert len(rules) == 1
    
    def test_move_to_tabs(self):
        """Test: move\tto\t"folder" with tabs"""
        text = 'if sender is "x" then move\tto\t"folder";'
        rules = parse_rules(text)
        assert len(rules) == 1


class TestParserMultipleRules:
    """Test parsing multiple rules."""
    
    def test_multiple_rules(self):
        """Test parsing multiple rules from one file."""
        text = '''
        if sender is "boss" then tag "priority";
        if sender contains "newsletter" then archive;
        if has attachment and sender contains "company" then tag "review";
        '''
        rules = parse_rules(text)
        assert len(rules) == 3


class TestQueryParser:
    """Test AgentQuery parser."""
    
    def test_show_emails(self):
        """Test: show emails"""
        result = parse_query("show emails")
        assert result['action'] == 'show'
    
    def test_show_with_from_filter(self):
        """Test: show emails from "boss" """
        result = parse_query('show emails from "boss"')
        assert result['action'] == 'show'
        assert 'from' in result['filters']
    
    def test_help_command(self):
        """Test: help"""
        result = parse_query("help")
        assert result['action'] == 'help'
    
    def test_list_rules(self):
        """Test: show rules"""
        result = parse_query("show rules")
        assert result['action'] == 'list_rules'


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
