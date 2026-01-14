# Generated from grammar/AgentQuery.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .AgentQueryParser import AgentQueryParser
else:
    from AgentQueryParser import AgentQueryParser

# This class defines a complete generic visitor for a parse tree produced by AgentQueryParser.

class AgentQueryVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by AgentQueryParser#query.
    def visitQuery(self, ctx:AgentQueryParser.QueryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#command.
    def visitCommand(self, ctx:AgentQueryParser.CommandContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#show_cmd.
    def visitShow_cmd(self, ctx:AgentQueryParser.Show_cmdContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#email_filter.
    def visitEmail_filter(self, ctx:AgentQueryParser.Email_filterContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#from_clause.
    def visitFrom_clause(self, ctx:AgentQueryParser.From_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#about_clause.
    def visitAbout_clause(self, ctx:AgentQueryParser.About_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#time_clause.
    def visitTime_clause(self, ctx:AgentQueryParser.Time_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#attach_clause.
    def visitAttach_clause(self, ctx:AgentQueryParser.Attach_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#action_cmd.
    def visitAction_cmd(self, ctx:AgentQueryParser.Action_cmdContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#action_verb.
    def visitAction_verb(self, ctx:AgentQueryParser.Action_verbContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#email_reference.
    def visitEmail_reference(self, ctx:AgentQueryParser.Email_referenceContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#match_clause.
    def visitMatch_clause(self, ctx:AgentQueryParser.Match_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#to_clause.
    def visitTo_clause(self, ctx:AgentQueryParser.To_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#create_rule_cmd.
    def visitCreate_rule_cmd(self, ctx:AgentQueryParser.Create_rule_cmdContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#if_clause.
    def visitIf_clause(self, ctx:AgentQueryParser.If_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#action_verb_text.
    def visitAction_verb_text(self, ctx:AgentQueryParser.Action_verb_textContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#condition_text.
    def visitCondition_text(self, ctx:AgentQueryParser.Condition_textContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#help_cmd.
    def visitHelp_cmd(self, ctx:AgentQueryParser.Help_cmdContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#status_cmd.
    def visitStatus_cmd(self, ctx:AgentQueryParser.Status_cmdContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#number.
    def visitNumber(self, ctx:AgentQueryParser.NumberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#timeUnit.
    def visitTimeUnit(self, ctx:AgentQueryParser.TimeUnitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#email_or_name.
    def visitEmail_or_name(self, ctx:AgentQueryParser.Email_or_nameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AgentQueryParser#word_or_phrase.
    def visitWord_or_phrase(self, ctx:AgentQueryParser.Word_or_phraseContext):
        return self.visitChildren(ctx)



del AgentQueryParser