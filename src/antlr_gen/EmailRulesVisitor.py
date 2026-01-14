# Generated from grammar/EmailRules.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .EmailRulesParser import EmailRulesParser
else:
    from EmailRulesParser import EmailRulesParser

# This class defines a complete generic visitor for a parse tree produced by EmailRulesParser.

class EmailRulesVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by EmailRulesParser#program.
    def visitProgram(self, ctx:EmailRulesParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#rule.
    def visitRule(self, ctx:EmailRulesParser.RuleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#workflow.
    def visitWorkflow(self, ctx:EmailRulesParser.WorkflowContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#step.
    def visitStep(self, ctx:EmailRulesParser.StepContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#SimpleConditionRule.
    def visitSimpleConditionRule(self, ctx:EmailRulesParser.SimpleConditionRuleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#NotCondition.
    def visitNotCondition(self, ctx:EmailRulesParser.NotConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#ParenCondition.
    def visitParenCondition(self, ctx:EmailRulesParser.ParenConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#OrCondition.
    def visitOrCondition(self, ctx:EmailRulesParser.OrConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#AndCondition.
    def visitAndCondition(self, ctx:EmailRulesParser.AndConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#SenderMatch.
    def visitSenderMatch(self, ctx:EmailRulesParser.SenderMatchContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#SenderInList.
    def visitSenderInList(self, ctx:EmailRulesParser.SenderInListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#SubjectMatch.
    def visitSubjectMatch(self, ctx:EmailRulesParser.SubjectMatchContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#SubjectRegex.
    def visitSubjectRegex(self, ctx:EmailRulesParser.SubjectRegexContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#BodyMatch.
    def visitBodyMatch(self, ctx:EmailRulesParser.BodyMatchContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#HasAttachment.
    def visitHasAttachment(self, ctx:EmailRulesParser.HasAttachmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#ReceivedTime.
    def visitReceivedTime(self, ctx:EmailRulesParser.ReceivedTimeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#TagAction.
    def visitTagAction(self, ctx:EmailRulesParser.TagActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#MoveAction.
    def visitMoveAction(self, ctx:EmailRulesParser.MoveActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#DeleteAction.
    def visitDeleteAction(self, ctx:EmailRulesParser.DeleteActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#ArchiveAction.
    def visitArchiveAction(self, ctx:EmailRulesParser.ArchiveActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#StarAction.
    def visitStarAction(self, ctx:EmailRulesParser.StarActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#LogAction.
    def visitLogAction(self, ctx:EmailRulesParser.LogActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#operator.
    def visitOperator(self, ctx:EmailRulesParser.OperatorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#priority.
    def visitPriority(self, ctx:EmailRulesParser.PriorityContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#list.
    def visitList(self, ctx:EmailRulesParser.ListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EmailRulesParser#timeUnit.
    def visitTimeUnit(self, ctx:EmailRulesParser.TimeUnitContext):
        return self.visitChildren(ctx)



del EmailRulesParser