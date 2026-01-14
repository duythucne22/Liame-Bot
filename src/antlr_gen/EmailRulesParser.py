# Generated from grammar/EmailRules.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,48,149,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,1,0,1,0,4,0,25,8,0,11,0,12,0,
        26,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,5,1,37,8,1,10,1,12,1,40,9,1,1,
        1,3,1,43,8,1,1,1,1,1,1,2,1,2,1,2,1,2,4,2,51,8,2,11,2,12,2,52,1,2,
        1,2,1,3,1,3,1,3,1,3,1,3,1,3,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,3,4,
        71,8,4,1,4,1,4,1,4,1,4,1,4,1,4,5,4,79,8,4,10,4,12,4,82,9,4,1,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,108,8,5,1,6,1,6,1,6,1,6,1,6,1,6,1,
        6,1,6,1,6,1,6,3,6,120,8,6,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,3,7,130,
        8,7,1,8,1,8,1,8,1,8,1,9,1,9,1,9,1,9,5,9,140,8,9,10,9,12,9,143,9,
        9,1,9,1,9,1,10,1,10,1,10,0,1,8,11,0,2,4,6,8,10,12,14,16,18,20,0,
        1,1,0,34,37,162,0,24,1,0,0,0,2,30,1,0,0,0,4,46,1,0,0,0,6,56,1,0,
        0,0,8,70,1,0,0,0,10,107,1,0,0,0,12,119,1,0,0,0,14,129,1,0,0,0,16,
        131,1,0,0,0,18,135,1,0,0,0,20,146,1,0,0,0,22,25,3,2,1,0,23,25,3,
        4,2,0,24,22,1,0,0,0,24,23,1,0,0,0,25,26,1,0,0,0,26,24,1,0,0,0,26,
        27,1,0,0,0,27,28,1,0,0,0,28,29,5,0,0,1,29,1,1,0,0,0,30,31,5,1,0,
        0,31,32,3,8,4,0,32,33,5,2,0,0,33,38,3,12,6,0,34,35,5,3,0,0,35,37,
        3,12,6,0,36,34,1,0,0,0,37,40,1,0,0,0,38,36,1,0,0,0,38,39,1,0,0,0,
        39,42,1,0,0,0,40,38,1,0,0,0,41,43,3,16,8,0,42,41,1,0,0,0,42,43,1,
        0,0,0,43,44,1,0,0,0,44,45,5,44,0,0,45,3,1,0,0,0,46,47,5,6,0,0,47,
        48,5,30,0,0,48,50,5,40,0,0,49,51,3,6,3,0,50,49,1,0,0,0,51,52,1,0,
        0,0,52,50,1,0,0,0,52,53,1,0,0,0,53,54,1,0,0,0,54,55,5,41,0,0,55,
        5,1,0,0,0,56,57,5,7,0,0,57,58,5,30,0,0,58,59,5,46,0,0,59,60,3,12,
        6,0,60,61,5,44,0,0,61,7,1,0,0,0,62,63,6,4,-1,0,63,64,5,5,0,0,64,
        71,3,8,4,5,65,66,5,38,0,0,66,67,3,8,4,0,67,68,5,39,0,0,68,71,1,0,
        0,0,69,71,3,10,5,0,70,62,1,0,0,0,70,65,1,0,0,0,70,69,1,0,0,0,71,
        80,1,0,0,0,72,73,10,3,0,0,73,74,5,3,0,0,74,79,3,8,4,4,75,76,10,2,
        0,0,76,77,5,4,0,0,77,79,3,8,4,3,78,72,1,0,0,0,78,75,1,0,0,0,79,82,
        1,0,0,0,80,78,1,0,0,0,80,81,1,0,0,0,81,9,1,0,0,0,82,80,1,0,0,0,83,
        84,5,8,0,0,84,85,3,14,7,0,85,86,5,31,0,0,86,108,1,0,0,0,87,88,5,
        8,0,0,88,89,5,19,0,0,89,108,3,18,9,0,90,91,5,9,0,0,91,92,3,14,7,
        0,92,93,5,31,0,0,93,108,1,0,0,0,94,95,5,9,0,0,95,96,5,29,0,0,96,
        108,5,32,0,0,97,98,5,10,0,0,98,99,3,14,7,0,99,100,5,31,0,0,100,108,
        1,0,0,0,101,102,5,12,0,0,102,108,5,13,0,0,103,104,5,11,0,0,104,105,
        5,18,0,0,105,106,5,33,0,0,106,108,3,20,10,0,107,83,1,0,0,0,107,87,
        1,0,0,0,107,90,1,0,0,0,107,94,1,0,0,0,107,97,1,0,0,0,107,101,1,0,
        0,0,107,103,1,0,0,0,108,11,1,0,0,0,109,110,5,20,0,0,110,120,5,31,
        0,0,111,112,5,21,0,0,112,113,5,22,0,0,113,120,5,31,0,0,114,120,5,
        23,0,0,115,120,5,24,0,0,116,120,5,25,0,0,117,118,5,26,0,0,118,120,
        5,31,0,0,119,109,1,0,0,0,119,111,1,0,0,0,119,114,1,0,0,0,119,115,
        1,0,0,0,119,116,1,0,0,0,119,117,1,0,0,0,120,13,1,0,0,0,121,130,5,
        14,0,0,122,130,5,15,0,0,123,124,5,16,0,0,124,130,5,27,0,0,125,126,
        5,17,0,0,126,130,5,27,0,0,127,128,5,5,0,0,128,130,5,14,0,0,129,121,
        1,0,0,0,129,122,1,0,0,0,129,123,1,0,0,0,129,125,1,0,0,0,129,127,
        1,0,0,0,130,15,1,0,0,0,131,132,5,27,0,0,132,133,5,28,0,0,133,134,
        5,33,0,0,134,17,1,0,0,0,135,136,5,42,0,0,136,141,5,31,0,0,137,138,
        5,45,0,0,138,140,5,31,0,0,139,137,1,0,0,0,140,143,1,0,0,0,141,139,
        1,0,0,0,141,142,1,0,0,0,142,144,1,0,0,0,143,141,1,0,0,0,144,145,
        5,43,0,0,145,19,1,0,0,0,146,147,7,0,0,0,147,21,1,0,0,0,12,24,26,
        38,42,52,70,78,80,107,119,129,141
    ]

class EmailRulesParser ( Parser ):

    grammarFileName = "EmailRules.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'if'", "'then'", "'and'", "'or'", "'not'", 
                     "'workflow'", "'step'", "'sender'", "'subject'", "'body'", 
                     "'received'", "'has'", "'attachment'", "'contains'", 
                     "'is'", "'starts'", "'ends'", "'within'", "'in'", "'tag'", 
                     "'move'", "'to'", "'delete'", "'archive'", "'star'", 
                     "'log'", "'with'", "'priority'", "'matches'", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'('", "')'", 
                     "'{'", "'}'", "'['", "']'", "';'", "','", "':'" ]

    symbolicNames = [ "<INVALID>", "IF", "THEN", "AND", "OR", "NOT", "WORKFLOW", 
                      "STEP", "SENDER", "SUBJECT", "BODY", "RECEIVED", "HAS", 
                      "ATTACHMENT", "CONTAINS", "EQUALS", "STARTS", "ENDS", 
                      "WITHIN", "IN", "TAG", "MOVE", "TO", "DELETE", "ARCHIVE", 
                      "STAR", "LOG", "WITH", "PRIORITY", "MATCHES", "IDENTIFIER", 
                      "STRING", "REGEX", "NUMBER", "DAYS", "HOURS", "WEEKS", 
                      "MONTHS", "LPAREN", "RPAREN", "LBRACE", "RBRACE", 
                      "LBRACKET", "RBRACKET", "SEMI", "COMMA", "COLON", 
                      "WS", "COMMENT" ]

    RULE_program = 0
    RULE_rule = 1
    RULE_workflow = 2
    RULE_step = 3
    RULE_condition = 4
    RULE_simple_condition = 5
    RULE_action = 6
    RULE_operator = 7
    RULE_priority = 8
    RULE_list = 9
    RULE_timeUnit = 10

    ruleNames =  [ "program", "rule", "workflow", "step", "condition", "simple_condition", 
                   "action", "operator", "priority", "list", "timeUnit" ]

    EOF = Token.EOF
    IF=1
    THEN=2
    AND=3
    OR=4
    NOT=5
    WORKFLOW=6
    STEP=7
    SENDER=8
    SUBJECT=9
    BODY=10
    RECEIVED=11
    HAS=12
    ATTACHMENT=13
    CONTAINS=14
    EQUALS=15
    STARTS=16
    ENDS=17
    WITHIN=18
    IN=19
    TAG=20
    MOVE=21
    TO=22
    DELETE=23
    ARCHIVE=24
    STAR=25
    LOG=26
    WITH=27
    PRIORITY=28
    MATCHES=29
    IDENTIFIER=30
    STRING=31
    REGEX=32
    NUMBER=33
    DAYS=34
    HOURS=35
    WEEKS=36
    MONTHS=37
    LPAREN=38
    RPAREN=39
    LBRACE=40
    RBRACE=41
    LBRACKET=42
    RBRACKET=43
    SEMI=44
    COMMA=45
    COLON=46
    WS=47
    COMMENT=48

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(EmailRulesParser.EOF, 0)

        def rule_(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(EmailRulesParser.RuleContext)
            else:
                return self.getTypedRuleContext(EmailRulesParser.RuleContext,i)


        def workflow(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(EmailRulesParser.WorkflowContext)
            else:
                return self.getTypedRuleContext(EmailRulesParser.WorkflowContext,i)


        def getRuleIndex(self):
            return EmailRulesParser.RULE_program

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = EmailRulesParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 24 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 24
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [1]:
                    self.state = 22
                    self.rule_()
                    pass
                elif token in [6]:
                    self.state = 23
                    self.workflow()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 26 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==1 or _la==6):
                    break

            self.state = 28
            self.match(EmailRulesParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RuleContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(EmailRulesParser.IF, 0)

        def condition(self):
            return self.getTypedRuleContext(EmailRulesParser.ConditionContext,0)


        def THEN(self):
            return self.getToken(EmailRulesParser.THEN, 0)

        def action(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(EmailRulesParser.ActionContext)
            else:
                return self.getTypedRuleContext(EmailRulesParser.ActionContext,i)


        def SEMI(self):
            return self.getToken(EmailRulesParser.SEMI, 0)

        def AND(self, i:int=None):
            if i is None:
                return self.getTokens(EmailRulesParser.AND)
            else:
                return self.getToken(EmailRulesParser.AND, i)

        def priority(self):
            return self.getTypedRuleContext(EmailRulesParser.PriorityContext,0)


        def getRuleIndex(self):
            return EmailRulesParser.RULE_rule

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRule" ):
                return visitor.visitRule(self)
            else:
                return visitor.visitChildren(self)




    def rule_(self):

        localctx = EmailRulesParser.RuleContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_rule)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 30
            self.match(EmailRulesParser.IF)
            self.state = 31
            self.condition(0)
            self.state = 32
            self.match(EmailRulesParser.THEN)
            self.state = 33
            self.action()
            self.state = 38
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==3:
                self.state = 34
                self.match(EmailRulesParser.AND)
                self.state = 35
                self.action()
                self.state = 40
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 42
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==27:
                self.state = 41
                self.priority()


            self.state = 44
            self.match(EmailRulesParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WorkflowContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WORKFLOW(self):
            return self.getToken(EmailRulesParser.WORKFLOW, 0)

        def IDENTIFIER(self):
            return self.getToken(EmailRulesParser.IDENTIFIER, 0)

        def LBRACE(self):
            return self.getToken(EmailRulesParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(EmailRulesParser.RBRACE, 0)

        def step(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(EmailRulesParser.StepContext)
            else:
                return self.getTypedRuleContext(EmailRulesParser.StepContext,i)


        def getRuleIndex(self):
            return EmailRulesParser.RULE_workflow

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWorkflow" ):
                return visitor.visitWorkflow(self)
            else:
                return visitor.visitChildren(self)




    def workflow(self):

        localctx = EmailRulesParser.WorkflowContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_workflow)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 46
            self.match(EmailRulesParser.WORKFLOW)
            self.state = 47
            self.match(EmailRulesParser.IDENTIFIER)
            self.state = 48
            self.match(EmailRulesParser.LBRACE)
            self.state = 50 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 49
                self.step()
                self.state = 52 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==7):
                    break

            self.state = 54
            self.match(EmailRulesParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StepContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STEP(self):
            return self.getToken(EmailRulesParser.STEP, 0)

        def IDENTIFIER(self):
            return self.getToken(EmailRulesParser.IDENTIFIER, 0)

        def COLON(self):
            return self.getToken(EmailRulesParser.COLON, 0)

        def action(self):
            return self.getTypedRuleContext(EmailRulesParser.ActionContext,0)


        def SEMI(self):
            return self.getToken(EmailRulesParser.SEMI, 0)

        def getRuleIndex(self):
            return EmailRulesParser.RULE_step

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStep" ):
                return visitor.visitStep(self)
            else:
                return visitor.visitChildren(self)




    def step(self):

        localctx = EmailRulesParser.StepContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_step)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 56
            self.match(EmailRulesParser.STEP)
            self.state = 57
            self.match(EmailRulesParser.IDENTIFIER)
            self.state = 58
            self.match(EmailRulesParser.COLON)
            self.state = 59
            self.action()
            self.state = 60
            self.match(EmailRulesParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return EmailRulesParser.RULE_condition

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class SimpleConditionRuleContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def simple_condition(self):
            return self.getTypedRuleContext(EmailRulesParser.Simple_conditionContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSimpleConditionRule" ):
                return visitor.visitSimpleConditionRule(self)
            else:
                return visitor.visitChildren(self)


    class NotConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NOT(self):
            return self.getToken(EmailRulesParser.NOT, 0)
        def condition(self):
            return self.getTypedRuleContext(EmailRulesParser.ConditionContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNotCondition" ):
                return visitor.visitNotCondition(self)
            else:
                return visitor.visitChildren(self)


    class ParenConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(EmailRulesParser.LPAREN, 0)
        def condition(self):
            return self.getTypedRuleContext(EmailRulesParser.ConditionContext,0)

        def RPAREN(self):
            return self.getToken(EmailRulesParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParenCondition" ):
                return visitor.visitParenCondition(self)
            else:
                return visitor.visitChildren(self)


    class OrConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def condition(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(EmailRulesParser.ConditionContext)
            else:
                return self.getTypedRuleContext(EmailRulesParser.ConditionContext,i)

        def OR(self):
            return self.getToken(EmailRulesParser.OR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrCondition" ):
                return visitor.visitOrCondition(self)
            else:
                return visitor.visitChildren(self)


    class AndConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def condition(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(EmailRulesParser.ConditionContext)
            else:
                return self.getTypedRuleContext(EmailRulesParser.ConditionContext,i)

        def AND(self):
            return self.getToken(EmailRulesParser.AND, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndCondition" ):
                return visitor.visitAndCondition(self)
            else:
                return visitor.visitChildren(self)



    def condition(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = EmailRulesParser.ConditionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 8
        self.enterRecursionRule(localctx, 8, self.RULE_condition, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 70
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [5]:
                localctx = EmailRulesParser.NotConditionContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 63
                self.match(EmailRulesParser.NOT)
                self.state = 64
                self.condition(5)
                pass
            elif token in [38]:
                localctx = EmailRulesParser.ParenConditionContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 65
                self.match(EmailRulesParser.LPAREN)
                self.state = 66
                self.condition(0)
                self.state = 67
                self.match(EmailRulesParser.RPAREN)
                pass
            elif token in [8, 9, 10, 11, 12]:
                localctx = EmailRulesParser.SimpleConditionRuleContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 69
                self.simple_condition()
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 80
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,7,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 78
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
                    if la_ == 1:
                        localctx = EmailRulesParser.AndConditionContext(self, EmailRulesParser.ConditionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_condition)
                        self.state = 72
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 73
                        self.match(EmailRulesParser.AND)
                        self.state = 74
                        self.condition(4)
                        pass

                    elif la_ == 2:
                        localctx = EmailRulesParser.OrConditionContext(self, EmailRulesParser.ConditionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_condition)
                        self.state = 75
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 76
                        self.match(EmailRulesParser.OR)
                        self.state = 77
                        self.condition(3)
                        pass

             
                self.state = 82
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,7,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class Simple_conditionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return EmailRulesParser.RULE_simple_condition

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class HasAttachmentContext(Simple_conditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.Simple_conditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def HAS(self):
            return self.getToken(EmailRulesParser.HAS, 0)
        def ATTACHMENT(self):
            return self.getToken(EmailRulesParser.ATTACHMENT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitHasAttachment" ):
                return visitor.visitHasAttachment(self)
            else:
                return visitor.visitChildren(self)


    class SenderMatchContext(Simple_conditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.Simple_conditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SENDER(self):
            return self.getToken(EmailRulesParser.SENDER, 0)
        def operator(self):
            return self.getTypedRuleContext(EmailRulesParser.OperatorContext,0)

        def STRING(self):
            return self.getToken(EmailRulesParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSenderMatch" ):
                return visitor.visitSenderMatch(self)
            else:
                return visitor.visitChildren(self)


    class SenderInListContext(Simple_conditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.Simple_conditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SENDER(self):
            return self.getToken(EmailRulesParser.SENDER, 0)
        def IN(self):
            return self.getToken(EmailRulesParser.IN, 0)
        def list_(self):
            return self.getTypedRuleContext(EmailRulesParser.ListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSenderInList" ):
                return visitor.visitSenderInList(self)
            else:
                return visitor.visitChildren(self)


    class SubjectMatchContext(Simple_conditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.Simple_conditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SUBJECT(self):
            return self.getToken(EmailRulesParser.SUBJECT, 0)
        def operator(self):
            return self.getTypedRuleContext(EmailRulesParser.OperatorContext,0)

        def STRING(self):
            return self.getToken(EmailRulesParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSubjectMatch" ):
                return visitor.visitSubjectMatch(self)
            else:
                return visitor.visitChildren(self)


    class BodyMatchContext(Simple_conditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.Simple_conditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def BODY(self):
            return self.getToken(EmailRulesParser.BODY, 0)
        def operator(self):
            return self.getTypedRuleContext(EmailRulesParser.OperatorContext,0)

        def STRING(self):
            return self.getToken(EmailRulesParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBodyMatch" ):
                return visitor.visitBodyMatch(self)
            else:
                return visitor.visitChildren(self)


    class ReceivedTimeContext(Simple_conditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.Simple_conditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def RECEIVED(self):
            return self.getToken(EmailRulesParser.RECEIVED, 0)
        def WITHIN(self):
            return self.getToken(EmailRulesParser.WITHIN, 0)
        def NUMBER(self):
            return self.getToken(EmailRulesParser.NUMBER, 0)
        def timeUnit(self):
            return self.getTypedRuleContext(EmailRulesParser.TimeUnitContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReceivedTime" ):
                return visitor.visitReceivedTime(self)
            else:
                return visitor.visitChildren(self)


    class SubjectRegexContext(Simple_conditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.Simple_conditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SUBJECT(self):
            return self.getToken(EmailRulesParser.SUBJECT, 0)
        def MATCHES(self):
            return self.getToken(EmailRulesParser.MATCHES, 0)
        def REGEX(self):
            return self.getToken(EmailRulesParser.REGEX, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSubjectRegex" ):
                return visitor.visitSubjectRegex(self)
            else:
                return visitor.visitChildren(self)



    def simple_condition(self):

        localctx = EmailRulesParser.Simple_conditionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_simple_condition)
        try:
            self.state = 107
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,8,self._ctx)
            if la_ == 1:
                localctx = EmailRulesParser.SenderMatchContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 83
                self.match(EmailRulesParser.SENDER)
                self.state = 84
                self.operator()
                self.state = 85
                self.match(EmailRulesParser.STRING)
                pass

            elif la_ == 2:
                localctx = EmailRulesParser.SenderInListContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 87
                self.match(EmailRulesParser.SENDER)
                self.state = 88
                self.match(EmailRulesParser.IN)
                self.state = 89
                self.list_()
                pass

            elif la_ == 3:
                localctx = EmailRulesParser.SubjectMatchContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 90
                self.match(EmailRulesParser.SUBJECT)
                self.state = 91
                self.operator()
                self.state = 92
                self.match(EmailRulesParser.STRING)
                pass

            elif la_ == 4:
                localctx = EmailRulesParser.SubjectRegexContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 94
                self.match(EmailRulesParser.SUBJECT)
                self.state = 95
                self.match(EmailRulesParser.MATCHES)
                self.state = 96
                self.match(EmailRulesParser.REGEX)
                pass

            elif la_ == 5:
                localctx = EmailRulesParser.BodyMatchContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 97
                self.match(EmailRulesParser.BODY)
                self.state = 98
                self.operator()
                self.state = 99
                self.match(EmailRulesParser.STRING)
                pass

            elif la_ == 6:
                localctx = EmailRulesParser.HasAttachmentContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 101
                self.match(EmailRulesParser.HAS)
                self.state = 102
                self.match(EmailRulesParser.ATTACHMENT)
                pass

            elif la_ == 7:
                localctx = EmailRulesParser.ReceivedTimeContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 103
                self.match(EmailRulesParser.RECEIVED)
                self.state = 104
                self.match(EmailRulesParser.WITHIN)
                self.state = 105
                self.match(EmailRulesParser.NUMBER)
                self.state = 106
                self.timeUnit()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ActionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return EmailRulesParser.RULE_action

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class MoveActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def MOVE(self):
            return self.getToken(EmailRulesParser.MOVE, 0)
        def TO(self):
            return self.getToken(EmailRulesParser.TO, 0)
        def STRING(self):
            return self.getToken(EmailRulesParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMoveAction" ):
                return visitor.visitMoveAction(self)
            else:
                return visitor.visitChildren(self)


    class LogActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LOG(self):
            return self.getToken(EmailRulesParser.LOG, 0)
        def STRING(self):
            return self.getToken(EmailRulesParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLogAction" ):
                return visitor.visitLogAction(self)
            else:
                return visitor.visitChildren(self)


    class ArchiveActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ARCHIVE(self):
            return self.getToken(EmailRulesParser.ARCHIVE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArchiveAction" ):
                return visitor.visitArchiveAction(self)
            else:
                return visitor.visitChildren(self)


    class StarActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STAR(self):
            return self.getToken(EmailRulesParser.STAR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStarAction" ):
                return visitor.visitStarAction(self)
            else:
                return visitor.visitChildren(self)


    class DeleteActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DELETE(self):
            return self.getToken(EmailRulesParser.DELETE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeleteAction" ):
                return visitor.visitDeleteAction(self)
            else:
                return visitor.visitChildren(self)


    class TagActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a EmailRulesParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def TAG(self):
            return self.getToken(EmailRulesParser.TAG, 0)
        def STRING(self):
            return self.getToken(EmailRulesParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTagAction" ):
                return visitor.visitTagAction(self)
            else:
                return visitor.visitChildren(self)



    def action(self):

        localctx = EmailRulesParser.ActionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_action)
        try:
            self.state = 119
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [20]:
                localctx = EmailRulesParser.TagActionContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 109
                self.match(EmailRulesParser.TAG)
                self.state = 110
                self.match(EmailRulesParser.STRING)
                pass
            elif token in [21]:
                localctx = EmailRulesParser.MoveActionContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 111
                self.match(EmailRulesParser.MOVE)
                self.state = 112
                self.match(EmailRulesParser.TO)
                self.state = 113
                self.match(EmailRulesParser.STRING)
                pass
            elif token in [23]:
                localctx = EmailRulesParser.DeleteActionContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 114
                self.match(EmailRulesParser.DELETE)
                pass
            elif token in [24]:
                localctx = EmailRulesParser.ArchiveActionContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 115
                self.match(EmailRulesParser.ARCHIVE)
                pass
            elif token in [25]:
                localctx = EmailRulesParser.StarActionContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 116
                self.match(EmailRulesParser.STAR)
                pass
            elif token in [26]:
                localctx = EmailRulesParser.LogActionContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 117
                self.match(EmailRulesParser.LOG)
                self.state = 118
                self.match(EmailRulesParser.STRING)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONTAINS(self):
            return self.getToken(EmailRulesParser.CONTAINS, 0)

        def EQUALS(self):
            return self.getToken(EmailRulesParser.EQUALS, 0)

        def STARTS(self):
            return self.getToken(EmailRulesParser.STARTS, 0)

        def WITH(self):
            return self.getToken(EmailRulesParser.WITH, 0)

        def ENDS(self):
            return self.getToken(EmailRulesParser.ENDS, 0)

        def NOT(self):
            return self.getToken(EmailRulesParser.NOT, 0)

        def getRuleIndex(self):
            return EmailRulesParser.RULE_operator

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperator" ):
                return visitor.visitOperator(self)
            else:
                return visitor.visitChildren(self)




    def operator(self):

        localctx = EmailRulesParser.OperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_operator)
        try:
            self.state = 129
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [14]:
                self.enterOuterAlt(localctx, 1)
                self.state = 121
                self.match(EmailRulesParser.CONTAINS)
                pass
            elif token in [15]:
                self.enterOuterAlt(localctx, 2)
                self.state = 122
                self.match(EmailRulesParser.EQUALS)
                pass
            elif token in [16]:
                self.enterOuterAlt(localctx, 3)
                self.state = 123
                self.match(EmailRulesParser.STARTS)
                self.state = 124
                self.match(EmailRulesParser.WITH)
                pass
            elif token in [17]:
                self.enterOuterAlt(localctx, 4)
                self.state = 125
                self.match(EmailRulesParser.ENDS)
                self.state = 126
                self.match(EmailRulesParser.WITH)
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 5)
                self.state = 127
                self.match(EmailRulesParser.NOT)
                self.state = 128
                self.match(EmailRulesParser.CONTAINS)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PriorityContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WITH(self):
            return self.getToken(EmailRulesParser.WITH, 0)

        def PRIORITY(self):
            return self.getToken(EmailRulesParser.PRIORITY, 0)

        def NUMBER(self):
            return self.getToken(EmailRulesParser.NUMBER, 0)

        def getRuleIndex(self):
            return EmailRulesParser.RULE_priority

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPriority" ):
                return visitor.visitPriority(self)
            else:
                return visitor.visitChildren(self)




    def priority(self):

        localctx = EmailRulesParser.PriorityContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_priority)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 131
            self.match(EmailRulesParser.WITH)
            self.state = 132
            self.match(EmailRulesParser.PRIORITY)
            self.state = 133
            self.match(EmailRulesParser.NUMBER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACKET(self):
            return self.getToken(EmailRulesParser.LBRACKET, 0)

        def STRING(self, i:int=None):
            if i is None:
                return self.getTokens(EmailRulesParser.STRING)
            else:
                return self.getToken(EmailRulesParser.STRING, i)

        def RBRACKET(self):
            return self.getToken(EmailRulesParser.RBRACKET, 0)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(EmailRulesParser.COMMA)
            else:
                return self.getToken(EmailRulesParser.COMMA, i)

        def getRuleIndex(self):
            return EmailRulesParser.RULE_list

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitList" ):
                return visitor.visitList(self)
            else:
                return visitor.visitChildren(self)




    def list_(self):

        localctx = EmailRulesParser.ListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_list)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 135
            self.match(EmailRulesParser.LBRACKET)
            self.state = 136
            self.match(EmailRulesParser.STRING)
            self.state = 141
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==45:
                self.state = 137
                self.match(EmailRulesParser.COMMA)
                self.state = 138
                self.match(EmailRulesParser.STRING)
                self.state = 143
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 144
            self.match(EmailRulesParser.RBRACKET)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TimeUnitContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DAYS(self):
            return self.getToken(EmailRulesParser.DAYS, 0)

        def HOURS(self):
            return self.getToken(EmailRulesParser.HOURS, 0)

        def WEEKS(self):
            return self.getToken(EmailRulesParser.WEEKS, 0)

        def MONTHS(self):
            return self.getToken(EmailRulesParser.MONTHS, 0)

        def getRuleIndex(self):
            return EmailRulesParser.RULE_timeUnit

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTimeUnit" ):
                return visitor.visitTimeUnit(self)
            else:
                return visitor.visitChildren(self)




    def timeUnit(self):

        localctx = EmailRulesParser.TimeUnitContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_timeUnit)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 146
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 257698037760) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[4] = self.condition_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def condition_sempred(self, localctx:ConditionContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 2)
         




