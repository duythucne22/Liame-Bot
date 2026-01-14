# Generated from grammar/AgentQuery.g4 by ANTLR 4.13.1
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
        4,1,54,208,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,1,0,1,0,1,0,1,1,1,1,1,1,1,1,1,1,3,1,55,
        8,1,1,2,1,2,3,2,59,8,2,1,2,1,2,1,2,3,2,64,8,2,1,2,1,2,1,2,3,2,69,
        8,2,1,2,3,2,72,8,2,1,3,3,3,75,8,3,1,3,1,3,3,3,79,8,3,1,3,3,3,82,
        8,3,1,3,3,3,85,8,3,1,3,3,3,88,8,3,1,4,1,4,1,4,1,5,1,5,1,5,1,6,1,
        6,3,6,98,8,6,1,6,3,6,101,8,6,1,6,1,6,1,6,1,7,1,7,1,7,1,8,1,8,1,8,
        1,8,3,8,113,8,8,1,9,1,9,1,10,1,10,1,10,1,10,1,10,1,10,1,10,1,10,
        1,10,1,10,1,10,1,10,1,10,3,10,130,8,10,1,11,1,11,1,11,1,11,1,11,
        1,11,3,11,138,8,11,1,12,1,12,1,12,1,13,1,13,3,13,145,8,13,1,13,1,
        13,3,13,149,8,13,1,13,1,13,1,13,1,13,1,14,1,14,1,14,1,15,1,15,5,
        15,160,8,15,10,15,12,15,163,9,15,1,16,1,16,5,16,167,8,16,10,16,12,
        16,170,9,16,1,17,1,17,1,17,1,17,1,17,3,17,177,8,17,1,18,1,18,1,18,
        1,18,1,18,3,18,184,8,18,1,19,1,19,1,20,1,20,1,21,1,21,1,21,3,21,
        193,8,21,1,21,3,21,196,8,21,1,22,1,22,1,22,5,22,201,8,22,10,22,12,
        22,204,9,22,3,22,206,8,22,1,22,0,0,23,0,2,4,6,8,10,12,14,16,18,20,
        22,24,26,28,30,32,34,36,38,40,42,44,0,7,1,0,5,8,2,0,5,5,7,7,2,0,
        13,13,15,16,2,0,17,17,19,19,2,0,24,27,29,29,1,0,30,31,1,0,1,4,221,
        0,46,1,0,0,0,2,54,1,0,0,0,4,71,1,0,0,0,6,74,1,0,0,0,8,89,1,0,0,0,
        10,92,1,0,0,0,12,95,1,0,0,0,14,105,1,0,0,0,16,108,1,0,0,0,18,114,
        1,0,0,0,20,129,1,0,0,0,22,137,1,0,0,0,24,139,1,0,0,0,26,142,1,0,
        0,0,28,154,1,0,0,0,30,157,1,0,0,0,32,164,1,0,0,0,34,176,1,0,0,0,
        36,183,1,0,0,0,38,185,1,0,0,0,40,187,1,0,0,0,42,195,1,0,0,0,44,205,
        1,0,0,0,46,47,3,2,1,0,47,48,5,0,0,1,48,1,1,0,0,0,49,55,3,4,2,0,50,
        55,3,16,8,0,51,55,3,26,13,0,52,55,3,34,17,0,53,55,3,36,18,0,54,49,
        1,0,0,0,54,50,1,0,0,0,54,51,1,0,0,0,54,52,1,0,0,0,54,53,1,0,0,0,
        55,3,1,0,0,0,56,58,7,0,0,0,57,59,5,9,0,0,58,57,1,0,0,0,58,59,1,0,
        0,0,59,60,1,0,0,0,60,72,3,6,3,0,61,63,7,1,0,0,62,64,5,10,0,0,63,
        62,1,0,0,0,63,64,1,0,0,0,64,65,1,0,0,0,65,72,5,34,0,0,66,68,7,1,
        0,0,67,69,5,10,0,0,68,67,1,0,0,0,68,69,1,0,0,0,69,70,1,0,0,0,70,
        72,5,35,0,0,71,56,1,0,0,0,71,61,1,0,0,0,71,66,1,0,0,0,72,5,1,0,0,
        0,73,75,7,2,0,0,74,73,1,0,0,0,74,75,1,0,0,0,75,76,1,0,0,0,76,78,
        5,14,0,0,77,79,3,8,4,0,78,77,1,0,0,0,78,79,1,0,0,0,79,81,1,0,0,0,
        80,82,3,10,5,0,81,80,1,0,0,0,81,82,1,0,0,0,82,84,1,0,0,0,83,85,3,
        12,6,0,84,83,1,0,0,0,84,85,1,0,0,0,85,87,1,0,0,0,86,88,3,14,7,0,
        87,86,1,0,0,0,87,88,1,0,0,0,88,7,1,0,0,0,89,90,5,17,0,0,90,91,3,
        42,21,0,91,9,1,0,0,0,92,93,5,18,0,0,93,94,3,44,22,0,94,11,1,0,0,
        0,95,97,7,3,0,0,96,98,5,20,0,0,97,96,1,0,0,0,97,98,1,0,0,0,98,100,
        1,0,0,0,99,101,5,21,0,0,100,99,1,0,0,0,100,101,1,0,0,0,101,102,1,
        0,0,0,102,103,3,38,19,0,103,104,3,40,20,0,104,13,1,0,0,0,105,106,
        5,22,0,0,106,107,5,23,0,0,107,15,1,0,0,0,108,109,3,18,9,0,109,112,
        3,20,10,0,110,113,3,22,11,0,111,113,3,24,12,0,112,110,1,0,0,0,112,
        111,1,0,0,0,112,113,1,0,0,0,113,17,1,0,0,0,114,115,7,4,0,0,115,19,
        1,0,0,0,116,117,5,11,0,0,117,130,5,14,0,0,118,119,5,12,0,0,119,130,
        5,14,0,0,120,130,5,14,0,0,121,122,5,13,0,0,122,130,5,14,0,0,123,
        124,5,15,0,0,124,130,5,14,0,0,125,126,5,20,0,0,126,130,5,54,0,0,
        127,128,5,20,0,0,128,130,5,14,0,0,129,116,1,0,0,0,129,118,1,0,0,
        0,129,120,1,0,0,0,129,121,1,0,0,0,129,123,1,0,0,0,129,125,1,0,0,
        0,129,127,1,0,0,0,130,21,1,0,0,0,131,132,5,17,0,0,132,138,3,44,22,
        0,133,134,5,18,0,0,134,138,3,44,22,0,135,136,5,22,0,0,136,138,5,
        23,0,0,137,131,1,0,0,0,137,133,1,0,0,0,137,135,1,0,0,0,138,23,1,
        0,0,0,139,140,5,46,0,0,140,141,3,44,22,0,141,25,1,0,0,0,142,144,
        7,5,0,0,143,145,5,32,0,0,144,143,1,0,0,0,144,145,1,0,0,0,145,146,
        1,0,0,0,146,148,5,33,0,0,147,149,5,47,0,0,148,147,1,0,0,0,148,149,
        1,0,0,0,149,150,1,0,0,0,150,151,3,28,14,0,151,152,5,37,0,0,152,153,
        3,30,15,0,153,27,1,0,0,0,154,155,5,36,0,0,155,156,3,32,16,0,156,
        29,1,0,0,0,157,161,5,49,0,0,158,160,5,49,0,0,159,158,1,0,0,0,160,
        163,1,0,0,0,161,159,1,0,0,0,161,162,1,0,0,0,162,31,1,0,0,0,163,161,
        1,0,0,0,164,168,5,49,0,0,165,167,5,49,0,0,166,165,1,0,0,0,167,170,
        1,0,0,0,168,166,1,0,0,0,168,169,1,0,0,0,169,33,1,0,0,0,170,168,1,
        0,0,0,171,177,5,38,0,0,172,173,5,39,0,0,173,174,5,40,0,0,174,175,
        5,41,0,0,175,177,5,42,0,0,176,171,1,0,0,0,176,172,1,0,0,0,177,35,
        1,0,0,0,178,179,5,39,0,0,179,184,5,34,0,0,180,184,5,43,0,0,181,182,
        5,5,0,0,182,184,5,44,0,0,183,178,1,0,0,0,183,180,1,0,0,0,183,181,
        1,0,0,0,184,37,1,0,0,0,185,186,5,48,0,0,186,39,1,0,0,0,187,188,7,
        6,0,0,188,41,1,0,0,0,189,192,5,49,0,0,190,191,5,51,0,0,191,193,5,
        49,0,0,192,190,1,0,0,0,192,193,1,0,0,0,193,196,1,0,0,0,194,196,5,
        50,0,0,195,189,1,0,0,0,195,194,1,0,0,0,196,43,1,0,0,0,197,206,5,
        50,0,0,198,202,5,49,0,0,199,201,5,49,0,0,200,199,1,0,0,0,201,204,
        1,0,0,0,202,200,1,0,0,0,202,203,1,0,0,0,203,206,1,0,0,0,204,202,
        1,0,0,0,205,197,1,0,0,0,205,198,1,0,0,0,206,45,1,0,0,0,25,54,58,
        63,68,71,74,78,81,84,87,97,100,112,129,137,144,148,161,168,176,183,
        192,195,202,205
    ]

class AgentQueryParser ( Parser ):

    grammarFileName = "AgentQuery.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'days'", "'hours'", "'weeks'", "'months'", 
                     "'show'", "'find'", "'list'", "'get'", "'me'", "'my'", 
                     "'this'", "'these'", "'all'", "<INVALID>", "<INVALID>", 
                     "'read'", "'from'", "<INVALID>", "'in'", "'the'", "<INVALID>", 
                     "'with'", "<INVALID>", "'move'", "<INVALID>", "<INVALID>", 
                     "'archive'", "'mark'", "'star'", "<INVALID>", "'add'", 
                     "<INVALID>", "'rule'", "'rules'", "'workflows'", "'if'", 
                     "'then'", "<INVALID>", "'what'", "'can'", "'you'", 
                     "'do'", "'status'", "'stats'", "<INVALID>", "'to'", 
                     "':'", "<INVALID>", "<INVALID>", "<INVALID>", "'@'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "SHOW", "FIND", "LIST", "GET", "ME", 
                      "MY", "THIS", "THESE", "ALL", "EMAILS", "UNREAD", 
                      "READ", "FROM", "ABOUT", "IN", "THE", "LAST", "WITH", 
                      "ATTACHMENTS", "MOVE", "DELETE", "TAG", "ARCHIVE", 
                      "MARK", "STAR", "CREATE", "ADD", "A", "RULE", "RULES", 
                      "WORKFLOWS", "IF", "THEN", "HELP", "WHAT", "CAN", 
                      "YOU", "DO", "STATUS", "STATS", "MATCHING", "TO", 
                      "COLON", "NUMBER", "WORD", "QUOTED_STRING", "AT", 
                      "WS", "COMMENT", "EMAIL" ]

    RULE_query = 0
    RULE_command = 1
    RULE_show_cmd = 2
    RULE_email_filter = 3
    RULE_from_clause = 4
    RULE_about_clause = 5
    RULE_time_clause = 6
    RULE_attach_clause = 7
    RULE_action_cmd = 8
    RULE_action_verb = 9
    RULE_email_reference = 10
    RULE_match_clause = 11
    RULE_to_clause = 12
    RULE_create_rule_cmd = 13
    RULE_if_clause = 14
    RULE_action_verb_text = 15
    RULE_condition_text = 16
    RULE_help_cmd = 17
    RULE_status_cmd = 18
    RULE_number = 19
    RULE_timeUnit = 20
    RULE_email_or_name = 21
    RULE_word_or_phrase = 22

    ruleNames =  [ "query", "command", "show_cmd", "email_filter", "from_clause", 
                   "about_clause", "time_clause", "attach_clause", "action_cmd", 
                   "action_verb", "email_reference", "match_clause", "to_clause", 
                   "create_rule_cmd", "if_clause", "action_verb_text", "condition_text", 
                   "help_cmd", "status_cmd", "number", "timeUnit", "email_or_name", 
                   "word_or_phrase" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    SHOW=5
    FIND=6
    LIST=7
    GET=8
    ME=9
    MY=10
    THIS=11
    THESE=12
    ALL=13
    EMAILS=14
    UNREAD=15
    READ=16
    FROM=17
    ABOUT=18
    IN=19
    THE=20
    LAST=21
    WITH=22
    ATTACHMENTS=23
    MOVE=24
    DELETE=25
    TAG=26
    ARCHIVE=27
    MARK=28
    STAR=29
    CREATE=30
    ADD=31
    A=32
    RULE=33
    RULES=34
    WORKFLOWS=35
    IF=36
    THEN=37
    HELP=38
    WHAT=39
    CAN=40
    YOU=41
    DO=42
    STATUS=43
    STATS=44
    MATCHING=45
    TO=46
    COLON=47
    NUMBER=48
    WORD=49
    QUOTED_STRING=50
    AT=51
    WS=52
    COMMENT=53
    EMAIL=54

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class QueryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def command(self):
            return self.getTypedRuleContext(AgentQueryParser.CommandContext,0)


        def EOF(self):
            return self.getToken(AgentQueryParser.EOF, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_query

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitQuery" ):
                return visitor.visitQuery(self)
            else:
                return visitor.visitChildren(self)




    def query(self):

        localctx = AgentQueryParser.QueryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_query)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 46
            self.command()
            self.state = 47
            self.match(AgentQueryParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CommandContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def show_cmd(self):
            return self.getTypedRuleContext(AgentQueryParser.Show_cmdContext,0)


        def action_cmd(self):
            return self.getTypedRuleContext(AgentQueryParser.Action_cmdContext,0)


        def create_rule_cmd(self):
            return self.getTypedRuleContext(AgentQueryParser.Create_rule_cmdContext,0)


        def help_cmd(self):
            return self.getTypedRuleContext(AgentQueryParser.Help_cmdContext,0)


        def status_cmd(self):
            return self.getTypedRuleContext(AgentQueryParser.Status_cmdContext,0)


        def getRuleIndex(self):
            return AgentQueryParser.RULE_command

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCommand" ):
                return visitor.visitCommand(self)
            else:
                return visitor.visitChildren(self)




    def command(self):

        localctx = AgentQueryParser.CommandContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_command)
        try:
            self.state = 54
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,0,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 49
                self.show_cmd()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 50
                self.action_cmd()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 51
                self.create_rule_cmd()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 52
                self.help_cmd()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 53
                self.status_cmd()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Show_cmdContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def email_filter(self):
            return self.getTypedRuleContext(AgentQueryParser.Email_filterContext,0)


        def SHOW(self):
            return self.getToken(AgentQueryParser.SHOW, 0)

        def FIND(self):
            return self.getToken(AgentQueryParser.FIND, 0)

        def LIST(self):
            return self.getToken(AgentQueryParser.LIST, 0)

        def GET(self):
            return self.getToken(AgentQueryParser.GET, 0)

        def ME(self):
            return self.getToken(AgentQueryParser.ME, 0)

        def RULES(self):
            return self.getToken(AgentQueryParser.RULES, 0)

        def MY(self):
            return self.getToken(AgentQueryParser.MY, 0)

        def WORKFLOWS(self):
            return self.getToken(AgentQueryParser.WORKFLOWS, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_show_cmd

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitShow_cmd" ):
                return visitor.visitShow_cmd(self)
            else:
                return visitor.visitChildren(self)




    def show_cmd(self):

        localctx = AgentQueryParser.Show_cmdContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_show_cmd)
        self._la = 0 # Token type
        try:
            self.state = 71
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 56
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 480) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 58
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==9:
                    self.state = 57
                    self.match(AgentQueryParser.ME)


                self.state = 60
                self.email_filter()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 61
                _la = self._input.LA(1)
                if not(_la==5 or _la==7):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 63
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==10:
                    self.state = 62
                    self.match(AgentQueryParser.MY)


                self.state = 65
                self.match(AgentQueryParser.RULES)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 66
                _la = self._input.LA(1)
                if not(_la==5 or _la==7):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 68
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==10:
                    self.state = 67
                    self.match(AgentQueryParser.MY)


                self.state = 70
                self.match(AgentQueryParser.WORKFLOWS)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Email_filterContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EMAILS(self):
            return self.getToken(AgentQueryParser.EMAILS, 0)

        def from_clause(self):
            return self.getTypedRuleContext(AgentQueryParser.From_clauseContext,0)


        def about_clause(self):
            return self.getTypedRuleContext(AgentQueryParser.About_clauseContext,0)


        def time_clause(self):
            return self.getTypedRuleContext(AgentQueryParser.Time_clauseContext,0)


        def attach_clause(self):
            return self.getTypedRuleContext(AgentQueryParser.Attach_clauseContext,0)


        def ALL(self):
            return self.getToken(AgentQueryParser.ALL, 0)

        def UNREAD(self):
            return self.getToken(AgentQueryParser.UNREAD, 0)

        def READ(self):
            return self.getToken(AgentQueryParser.READ, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_email_filter

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEmail_filter" ):
                return visitor.visitEmail_filter(self)
            else:
                return visitor.visitChildren(self)




    def email_filter(self):

        localctx = AgentQueryParser.Email_filterContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_email_filter)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 74
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 106496) != 0):
                self.state = 73
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 106496) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


            self.state = 76
            self.match(AgentQueryParser.EMAILS)
            self.state = 78
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
            if la_ == 1:
                self.state = 77
                self.from_clause()


            self.state = 81
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==18:
                self.state = 80
                self.about_clause()


            self.state = 84
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==17 or _la==19:
                self.state = 83
                self.time_clause()


            self.state = 87
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==22:
                self.state = 86
                self.attach_clause()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class From_clauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FROM(self):
            return self.getToken(AgentQueryParser.FROM, 0)

        def email_or_name(self):
            return self.getTypedRuleContext(AgentQueryParser.Email_or_nameContext,0)


        def getRuleIndex(self):
            return AgentQueryParser.RULE_from_clause

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFrom_clause" ):
                return visitor.visitFrom_clause(self)
            else:
                return visitor.visitChildren(self)




    def from_clause(self):

        localctx = AgentQueryParser.From_clauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_from_clause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 89
            self.match(AgentQueryParser.FROM)
            self.state = 90
            self.email_or_name()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class About_clauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ABOUT(self):
            return self.getToken(AgentQueryParser.ABOUT, 0)

        def word_or_phrase(self):
            return self.getTypedRuleContext(AgentQueryParser.Word_or_phraseContext,0)


        def getRuleIndex(self):
            return AgentQueryParser.RULE_about_clause

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAbout_clause" ):
                return visitor.visitAbout_clause(self)
            else:
                return visitor.visitChildren(self)




    def about_clause(self):

        localctx = AgentQueryParser.About_clauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_about_clause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 92
            self.match(AgentQueryParser.ABOUT)
            self.state = 93
            self.word_or_phrase()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Time_clauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def number(self):
            return self.getTypedRuleContext(AgentQueryParser.NumberContext,0)


        def timeUnit(self):
            return self.getTypedRuleContext(AgentQueryParser.TimeUnitContext,0)


        def IN(self):
            return self.getToken(AgentQueryParser.IN, 0)

        def FROM(self):
            return self.getToken(AgentQueryParser.FROM, 0)

        def THE(self):
            return self.getToken(AgentQueryParser.THE, 0)

        def LAST(self):
            return self.getToken(AgentQueryParser.LAST, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_time_clause

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTime_clause" ):
                return visitor.visitTime_clause(self)
            else:
                return visitor.visitChildren(self)




    def time_clause(self):

        localctx = AgentQueryParser.Time_clauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_time_clause)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 95
            _la = self._input.LA(1)
            if not(_la==17 or _la==19):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 97
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==20:
                self.state = 96
                self.match(AgentQueryParser.THE)


            self.state = 100
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==21:
                self.state = 99
                self.match(AgentQueryParser.LAST)


            self.state = 102
            self.number()
            self.state = 103
            self.timeUnit()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Attach_clauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WITH(self):
            return self.getToken(AgentQueryParser.WITH, 0)

        def ATTACHMENTS(self):
            return self.getToken(AgentQueryParser.ATTACHMENTS, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_attach_clause

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAttach_clause" ):
                return visitor.visitAttach_clause(self)
            else:
                return visitor.visitChildren(self)




    def attach_clause(self):

        localctx = AgentQueryParser.Attach_clauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_attach_clause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 105
            self.match(AgentQueryParser.WITH)
            self.state = 106
            self.match(AgentQueryParser.ATTACHMENTS)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Action_cmdContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def action_verb(self):
            return self.getTypedRuleContext(AgentQueryParser.Action_verbContext,0)


        def email_reference(self):
            return self.getTypedRuleContext(AgentQueryParser.Email_referenceContext,0)


        def match_clause(self):
            return self.getTypedRuleContext(AgentQueryParser.Match_clauseContext,0)


        def to_clause(self):
            return self.getTypedRuleContext(AgentQueryParser.To_clauseContext,0)


        def getRuleIndex(self):
            return AgentQueryParser.RULE_action_cmd

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAction_cmd" ):
                return visitor.visitAction_cmd(self)
            else:
                return visitor.visitChildren(self)




    def action_cmd(self):

        localctx = AgentQueryParser.Action_cmdContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_action_cmd)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 108
            self.action_verb()
            self.state = 109
            self.email_reference()
            self.state = 112
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [17, 18, 22]:
                self.state = 110
                self.match_clause()
                pass
            elif token in [46]:
                self.state = 111
                self.to_clause()
                pass
            elif token in [-1]:
                pass
            else:
                pass
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Action_verbContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STAR(self):
            return self.getToken(AgentQueryParser.STAR, 0)

        def DELETE(self):
            return self.getToken(AgentQueryParser.DELETE, 0)

        def ARCHIVE(self):
            return self.getToken(AgentQueryParser.ARCHIVE, 0)

        def MOVE(self):
            return self.getToken(AgentQueryParser.MOVE, 0)

        def TAG(self):
            return self.getToken(AgentQueryParser.TAG, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_action_verb

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAction_verb" ):
                return visitor.visitAction_verb(self)
            else:
                return visitor.visitChildren(self)




    def action_verb(self):

        localctx = AgentQueryParser.Action_verbContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_action_verb)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 114
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 788529152) != 0)):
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


    class Email_referenceContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def THIS(self):
            return self.getToken(AgentQueryParser.THIS, 0)

        def EMAILS(self):
            return self.getToken(AgentQueryParser.EMAILS, 0)

        def THESE(self):
            return self.getToken(AgentQueryParser.THESE, 0)

        def ALL(self):
            return self.getToken(AgentQueryParser.ALL, 0)

        def UNREAD(self):
            return self.getToken(AgentQueryParser.UNREAD, 0)

        def THE(self):
            return self.getToken(AgentQueryParser.THE, 0)

        def EMAIL(self):
            return self.getToken(AgentQueryParser.EMAIL, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_email_reference

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEmail_reference" ):
                return visitor.visitEmail_reference(self)
            else:
                return visitor.visitChildren(self)




    def email_reference(self):

        localctx = AgentQueryParser.Email_referenceContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_email_reference)
        try:
            self.state = 129
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,13,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 116
                self.match(AgentQueryParser.THIS)
                self.state = 117
                self.match(AgentQueryParser.EMAILS)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 118
                self.match(AgentQueryParser.THESE)
                self.state = 119
                self.match(AgentQueryParser.EMAILS)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 120
                self.match(AgentQueryParser.EMAILS)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 121
                self.match(AgentQueryParser.ALL)
                self.state = 122
                self.match(AgentQueryParser.EMAILS)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 123
                self.match(AgentQueryParser.UNREAD)
                self.state = 124
                self.match(AgentQueryParser.EMAILS)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 125
                self.match(AgentQueryParser.THE)
                self.state = 126
                self.match(AgentQueryParser.EMAIL)
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 127
                self.match(AgentQueryParser.THE)
                self.state = 128
                self.match(AgentQueryParser.EMAILS)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Match_clauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FROM(self):
            return self.getToken(AgentQueryParser.FROM, 0)

        def word_or_phrase(self):
            return self.getTypedRuleContext(AgentQueryParser.Word_or_phraseContext,0)


        def ABOUT(self):
            return self.getToken(AgentQueryParser.ABOUT, 0)

        def WITH(self):
            return self.getToken(AgentQueryParser.WITH, 0)

        def ATTACHMENTS(self):
            return self.getToken(AgentQueryParser.ATTACHMENTS, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_match_clause

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMatch_clause" ):
                return visitor.visitMatch_clause(self)
            else:
                return visitor.visitChildren(self)




    def match_clause(self):

        localctx = AgentQueryParser.Match_clauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_match_clause)
        try:
            self.state = 137
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [17]:
                self.enterOuterAlt(localctx, 1)
                self.state = 131
                self.match(AgentQueryParser.FROM)
                self.state = 132
                self.word_or_phrase()
                pass
            elif token in [18]:
                self.enterOuterAlt(localctx, 2)
                self.state = 133
                self.match(AgentQueryParser.ABOUT)
                self.state = 134
                self.word_or_phrase()
                pass
            elif token in [22]:
                self.enterOuterAlt(localctx, 3)
                self.state = 135
                self.match(AgentQueryParser.WITH)
                self.state = 136
                self.match(AgentQueryParser.ATTACHMENTS)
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


    class To_clauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def TO(self):
            return self.getToken(AgentQueryParser.TO, 0)

        def word_or_phrase(self):
            return self.getTypedRuleContext(AgentQueryParser.Word_or_phraseContext,0)


        def getRuleIndex(self):
            return AgentQueryParser.RULE_to_clause

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTo_clause" ):
                return visitor.visitTo_clause(self)
            else:
                return visitor.visitChildren(self)




    def to_clause(self):

        localctx = AgentQueryParser.To_clauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_to_clause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 139
            self.match(AgentQueryParser.TO)
            self.state = 140
            self.word_or_phrase()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Create_rule_cmdContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RULE(self):
            return self.getToken(AgentQueryParser.RULE, 0)

        def if_clause(self):
            return self.getTypedRuleContext(AgentQueryParser.If_clauseContext,0)


        def THEN(self):
            return self.getToken(AgentQueryParser.THEN, 0)

        def action_verb_text(self):
            return self.getTypedRuleContext(AgentQueryParser.Action_verb_textContext,0)


        def CREATE(self):
            return self.getToken(AgentQueryParser.CREATE, 0)

        def ADD(self):
            return self.getToken(AgentQueryParser.ADD, 0)

        def A(self):
            return self.getToken(AgentQueryParser.A, 0)

        def COLON(self):
            return self.getToken(AgentQueryParser.COLON, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_create_rule_cmd

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCreate_rule_cmd" ):
                return visitor.visitCreate_rule_cmd(self)
            else:
                return visitor.visitChildren(self)




    def create_rule_cmd(self):

        localctx = AgentQueryParser.Create_rule_cmdContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_create_rule_cmd)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 142
            _la = self._input.LA(1)
            if not(_la==30 or _la==31):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 144
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==32:
                self.state = 143
                self.match(AgentQueryParser.A)


            self.state = 146
            self.match(AgentQueryParser.RULE)
            self.state = 148
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==47:
                self.state = 147
                self.match(AgentQueryParser.COLON)


            self.state = 150
            self.if_clause()
            self.state = 151
            self.match(AgentQueryParser.THEN)
            self.state = 152
            self.action_verb_text()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class If_clauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(AgentQueryParser.IF, 0)

        def condition_text(self):
            return self.getTypedRuleContext(AgentQueryParser.Condition_textContext,0)


        def getRuleIndex(self):
            return AgentQueryParser.RULE_if_clause

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIf_clause" ):
                return visitor.visitIf_clause(self)
            else:
                return visitor.visitChildren(self)




    def if_clause(self):

        localctx = AgentQueryParser.If_clauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_if_clause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 154
            self.match(AgentQueryParser.IF)
            self.state = 155
            self.condition_text()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Action_verb_textContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WORD(self, i:int=None):
            if i is None:
                return self.getTokens(AgentQueryParser.WORD)
            else:
                return self.getToken(AgentQueryParser.WORD, i)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_action_verb_text

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAction_verb_text" ):
                return visitor.visitAction_verb_text(self)
            else:
                return visitor.visitChildren(self)




    def action_verb_text(self):

        localctx = AgentQueryParser.Action_verb_textContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_action_verb_text)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 157
            self.match(AgentQueryParser.WORD)
            self.state = 161
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==49:
                self.state = 158
                self.match(AgentQueryParser.WORD)
                self.state = 163
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Condition_textContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WORD(self, i:int=None):
            if i is None:
                return self.getTokens(AgentQueryParser.WORD)
            else:
                return self.getToken(AgentQueryParser.WORD, i)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_condition_text

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondition_text" ):
                return visitor.visitCondition_text(self)
            else:
                return visitor.visitChildren(self)




    def condition_text(self):

        localctx = AgentQueryParser.Condition_textContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_condition_text)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 164
            self.match(AgentQueryParser.WORD)
            self.state = 168
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==49:
                self.state = 165
                self.match(AgentQueryParser.WORD)
                self.state = 170
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Help_cmdContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def HELP(self):
            return self.getToken(AgentQueryParser.HELP, 0)

        def WHAT(self):
            return self.getToken(AgentQueryParser.WHAT, 0)

        def CAN(self):
            return self.getToken(AgentQueryParser.CAN, 0)

        def YOU(self):
            return self.getToken(AgentQueryParser.YOU, 0)

        def DO(self):
            return self.getToken(AgentQueryParser.DO, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_help_cmd

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitHelp_cmd" ):
                return visitor.visitHelp_cmd(self)
            else:
                return visitor.visitChildren(self)




    def help_cmd(self):

        localctx = AgentQueryParser.Help_cmdContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_help_cmd)
        try:
            self.state = 176
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [38]:
                self.enterOuterAlt(localctx, 1)
                self.state = 171
                self.match(AgentQueryParser.HELP)
                pass
            elif token in [39]:
                self.enterOuterAlt(localctx, 2)
                self.state = 172
                self.match(AgentQueryParser.WHAT)
                self.state = 173
                self.match(AgentQueryParser.CAN)
                self.state = 174
                self.match(AgentQueryParser.YOU)
                self.state = 175
                self.match(AgentQueryParser.DO)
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


    class Status_cmdContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WHAT(self):
            return self.getToken(AgentQueryParser.WHAT, 0)

        def RULES(self):
            return self.getToken(AgentQueryParser.RULES, 0)

        def STATUS(self):
            return self.getToken(AgentQueryParser.STATUS, 0)

        def SHOW(self):
            return self.getToken(AgentQueryParser.SHOW, 0)

        def STATS(self):
            return self.getToken(AgentQueryParser.STATS, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_status_cmd

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatus_cmd" ):
                return visitor.visitStatus_cmd(self)
            else:
                return visitor.visitChildren(self)




    def status_cmd(self):

        localctx = AgentQueryParser.Status_cmdContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_status_cmd)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 183
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [39]:
                self.state = 178
                self.match(AgentQueryParser.WHAT)
                self.state = 179
                self.match(AgentQueryParser.RULES)
                pass
            elif token in [43]:
                self.state = 180
                self.match(AgentQueryParser.STATUS)
                pass
            elif token in [5]:
                self.state = 181
                self.match(AgentQueryParser.SHOW)
                self.state = 182
                self.match(AgentQueryParser.STATS)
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


    class NumberContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMBER(self):
            return self.getToken(AgentQueryParser.NUMBER, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_number

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumber" ):
                return visitor.visitNumber(self)
            else:
                return visitor.visitChildren(self)




    def number(self):

        localctx = AgentQueryParser.NumberContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_number)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 185
            self.match(AgentQueryParser.NUMBER)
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


        def getRuleIndex(self):
            return AgentQueryParser.RULE_timeUnit

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTimeUnit" ):
                return visitor.visitTimeUnit(self)
            else:
                return visitor.visitChildren(self)




    def timeUnit(self):

        localctx = AgentQueryParser.TimeUnitContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_timeUnit)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 187
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 30) != 0)):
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


    class Email_or_nameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WORD(self, i:int=None):
            if i is None:
                return self.getTokens(AgentQueryParser.WORD)
            else:
                return self.getToken(AgentQueryParser.WORD, i)

        def AT(self):
            return self.getToken(AgentQueryParser.AT, 0)

        def QUOTED_STRING(self):
            return self.getToken(AgentQueryParser.QUOTED_STRING, 0)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_email_or_name

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEmail_or_name" ):
                return visitor.visitEmail_or_name(self)
            else:
                return visitor.visitChildren(self)




    def email_or_name(self):

        localctx = AgentQueryParser.Email_or_nameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_email_or_name)
        self._la = 0 # Token type
        try:
            self.state = 195
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [49]:
                self.enterOuterAlt(localctx, 1)
                self.state = 189
                self.match(AgentQueryParser.WORD)
                self.state = 192
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==51:
                    self.state = 190
                    self.match(AgentQueryParser.AT)
                    self.state = 191
                    self.match(AgentQueryParser.WORD)


                pass
            elif token in [50]:
                self.enterOuterAlt(localctx, 2)
                self.state = 194
                self.match(AgentQueryParser.QUOTED_STRING)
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


    class Word_or_phraseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def QUOTED_STRING(self):
            return self.getToken(AgentQueryParser.QUOTED_STRING, 0)

        def WORD(self, i:int=None):
            if i is None:
                return self.getTokens(AgentQueryParser.WORD)
            else:
                return self.getToken(AgentQueryParser.WORD, i)

        def getRuleIndex(self):
            return AgentQueryParser.RULE_word_or_phrase

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWord_or_phrase" ):
                return visitor.visitWord_or_phrase(self)
            else:
                return visitor.visitChildren(self)




    def word_or_phrase(self):

        localctx = AgentQueryParser.Word_or_phraseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_word_or_phrase)
        self._la = 0 # Token type
        try:
            self.state = 205
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [50]:
                self.enterOuterAlt(localctx, 1)
                self.state = 197
                self.match(AgentQueryParser.QUOTED_STRING)
                pass
            elif token in [49]:
                self.enterOuterAlt(localctx, 2)
                self.state = 198
                self.match(AgentQueryParser.WORD)
                self.state = 202
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==49:
                    self.state = 199
                    self.match(AgentQueryParser.WORD)
                    self.state = 204
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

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





