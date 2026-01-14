"""
src/parser.py - ANTLR visitor implementations

Converts:
- EmailRules.g4 parse trees → Rule objects
- AgentQuery.g4 parse trees → Query dictionaries
"""

from antlr4 import *
from src.antlr_gen.EmailRulesLexer import EmailRulesLexer
from src.antlr_gen.EmailRulesParser import EmailRulesParser
from src.antlr_gen.EmailRulesVisitor import EmailRulesVisitor
from src.antlr_gen.AgentQueryLexer import AgentQueryLexer
from src.antlr_gen.AgentQueryParser import AgentQueryParser
from src.antlr_gen.AgentQueryVisitor import AgentQueryVisitor
from src.models import (
    Rule, Condition, Action,
    SenderCondition, SubjectCondition, HasAttachmentCondition,
    AndCondition, OrCondition, NotCondition,
    TagAction, MoveAction, DeleteAction, ArchiveAction, StarAction,
    Email
)
from typing import List, Dict, Any


class RuleVisitor(EmailRulesVisitor):
    """Visitor to convert EmailRules parse trees to Rule objects."""
    
    def visitProgram(self, ctx: EmailRulesParser.ProgramContext) -> List[Rule]:
        """Visit program node (list of rules)."""
        rules = []
        for child in ctx.getChildren():
            if isinstance(child, EmailRulesParser.RuleContext):
                rule = self.visit(child)
                if rule:
                    rules.append(rule)
        return rules
    
    def visitRule(self, ctx: EmailRulesParser.RuleContext) -> Rule:
        """Visit rule node: IF condition THEN action+ SEMI"""
        condition = self.visit(ctx.condition())
        actions = []
        for action_ctx in ctx.action():
            action = self.visit(action_ctx)
            if action:
                actions.append(action)
        
        return Rule(condition, actions)
    
    # ===== CONDITIONS =====
    
    def visitNotCondition(self, ctx: EmailRulesParser.NotConditionContext) -> Condition:
        """Visit NOT condition."""
        inner_condition = self.visit(ctx.condition())
        return NotCondition(inner_condition)
    
    def visitParenCondition(self, ctx: EmailRulesParser.ParenConditionContext) -> Condition:
        """Visit parenthesized condition."""
        return self.visit(ctx.condition())
    
    def visitAndCondition(self, ctx: EmailRulesParser.AndConditionContext) -> Condition:
        """Visit AND condition."""
        left = self.visit(ctx.condition(0))
        right = self.visit(ctx.condition(1))
        return AndCondition(left, right)
    
    def visitOrCondition(self, ctx: EmailRulesParser.OrConditionContext) -> Condition:
        """Visit OR condition."""
        left = self.visit(ctx.condition(0))
        right = self.visit(ctx.condition(1))
        return OrCondition(left, right)
    
    def visitSenderMatch(self, ctx: EmailRulesParser.SenderMatchContext) -> Condition:
        """Visit sender condition: SENDER operator STRING"""
        operator = ctx.operator().getText()
        value = ctx.STRING().getText()[1:-1]  # Remove quotes
        return SenderCondition(operator, value)
    
    def visitSubjectMatch(self, ctx: EmailRulesParser.SubjectMatchContext) -> Condition:
        """Visit subject condition: SUBJECT operator STRING"""
        operator = ctx.operator().getText()
        value = ctx.STRING().getText()[1:-1]  # Remove quotes
        return SubjectCondition(operator, value)
    
    def visitHasAttachment(self, ctx: EmailRulesParser.HasAttachmentContext) -> Condition:
        """Visit attachment condition: HAS ATTACHMENT"""
        return HasAttachmentCondition()
    
    # ===== ACTIONS =====
    
    def visitMoveAction(self, ctx: EmailRulesParser.MoveActionContext) -> Action:
        """Visit MOVE TO STRING action."""
        folder = ctx.STRING().getText()[1:-1]  # Remove quotes
        return MoveAction(folder)
    
    def visitTagAction(self, ctx: EmailRulesParser.TagActionContext) -> Action:
        """Visit TAG STRING action."""
        tag = ctx.STRING().getText()[1:-1]  # Remove quotes
        return TagAction(tag)
    
    def visitDeleteAction(self, ctx: EmailRulesParser.DeleteActionContext) -> Action:
        """Visit DELETE action."""
        return DeleteAction()
    
    def visitArchiveAction(self, ctx: EmailRulesParser.ArchiveActionContext) -> Action:
        """Visit ARCHIVE action."""
        return ArchiveAction()
    
    def visitStarAction(self, ctx: EmailRulesParser.StarActionContext) -> Action:
        """Visit STAR action."""
        return StarAction()


class QueryVisitor(AgentQueryVisitor):
    """Visitor to convert AgentQuery parse trees to dictionaries."""
    
    def visitQuery(self, ctx: AgentQueryParser.QueryContext) -> Dict[str, Any]:
        """Visit query node."""
        return self.visit(ctx.command())
    
    def visitShow_cmd(self, ctx: AgentQueryParser.Show_cmdContext) -> Dict[str, Any]:
        """Visit SHOW/SEARCH command."""
        # Case 1: SHOW RULES
        if ctx.RULES():
            return {'action': 'list_rules'}
            
        # Case 2: SHOW WORKFLOWS
        if ctx.WORKFLOWS():
            return {'action': 'list_workflows'}
            
        # Case 3: SHOW EMAILS (email_filter)
        if ctx.email_filter():
            filters = self.visit(ctx.email_filter())
            return {'action': 'show', 'filters': filters}
            
        return {'action': 'unknown'}
    
    def visitHelp_cmd(self, ctx: AgentQueryParser.Help_cmdContext) -> Dict[str, Any]:
        """Visit HELP command."""
        return {'action': 'help'}
    
    def visitEmail_filter(self, ctx: AgentQueryParser.Email_filterContext) -> Dict[str, Any]:
        """Visit email filter."""
        filters = {}
        
        # Handle UNREAD/READ/ALL
        if ctx.UNREAD():
            filters['unread'] = True
        elif ctx.READ():
            filters['read'] = True
            
        # Handle clauses
        if ctx.from_clause():
            filters['from'] = ctx.from_clause().email_or_name().getText().replace('"', '')
        
        if ctx.about_clause():
            filters['about'] = ctx.about_clause().word_or_phrase().getText().replace('"', '')
            
        if ctx.attach_clause():
            filters['has_attachment'] = True
            
        return filters

    def visitAction_cmd(self, ctx: AgentQueryParser.Action_cmdContext) -> Dict[str, Any]:
        """Visit ACTION command."""
        action_verb = ctx.action_verb().getText().lower()

        # Get email reference (optional)
        email_ref = ctx.email_reference().getText().lower() if ctx.email_reference() else "all emails"

        # Get filters (optional)
        filters = {}
        if ctx.match_clause():
            filters = self.visit(ctx.match_clause())

        # Get target folder/tag (optional)
        target = None
        if ctx.to_clause():
            target = ctx.to_clause().word_or_phrase().getText().replace('"', '')

        return {
            'action': action_verb,
            'email_ref': email_ref,
            'filters': filters,
            'target': target
        }

    def visitMatch_clause(self, ctx: AgentQueryParser.Match_clauseContext) -> Dict[str, Any]:
        """Visit match clause for actions."""
        filters = {}
        
        if ctx.FROM():
            filters['from'] = ctx.word_or_phrase().getText().replace('"', '')
        elif ctx.ABOUT():
            filters['about'] = ctx.word_or_phrase().getText().replace('"', '')
        elif ctx.WITH() and ctx.ATTACHMENTS():
            filters['has_attachment'] = True
            
        return filters


# ===== PARSE FUNCTIONS =====

def parse_rules(text: str) -> List[Rule]:
    """Parse EmailRules DSL text and return list of Rule objects."""
    try:
        input_stream = InputStream(text)
        lexer = EmailRulesLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = EmailRulesParser(stream)
        
        # Enable error handling
        parser.removeErrorListeners()
        parser.addErrorListener(CustomErrorListener())
        
        tree = parser.program()
        visitor = RuleVisitor()
        rules = visitor.visit(tree)
        
        return rules if rules else []
    except Exception as e:
        print(f"Error parsing rules: {e}")
        return []


def parse_query(text: str) -> Dict[str, Any]:
    """Parse AgentQuery text and return query dictionary."""
    try:
        input_stream = InputStream(text)
        lexer = AgentQueryLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = AgentQueryParser(stream)
        
        parser.removeErrorListeners()
        parser.addErrorListener(CustomErrorListener())
        
        tree = parser.query()
        visitor = QueryVisitor()
        query = visitor.visit(tree)
        
        return query if query else {}
    except Exception as e:
        print(f"Error parsing query: {e}")
        return {}


from antlr4.error.ErrorListener import ErrorListener

class CustomErrorListener(ErrorListener):
    """Custom error listener for better error messages."""
    
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        error_msg = f"Syntax Error at line {line}:{column} - {msg}"
        raise RuntimeError(error_msg)
