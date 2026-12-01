# Generated from grammar\CobolBasic.g4 by ANTLR 4.11.1
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .CobolBasicParser import CobolBasicParser
else:
    from CobolBasicParser import CobolBasicParser

# This class defines a complete generic visitor for a parse tree produced by CobolBasicParser.

class CobolBasicVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by CobolBasicParser#program.
    def visitProgram(self, ctx:CobolBasicParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#identificationDivision.
    def visitIdentificationDivision(self, ctx:CobolBasicParser.IdentificationDivisionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#dataDivision.
    def visitDataDivision(self, ctx:CobolBasicParser.DataDivisionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#dataItem.
    def visitDataItem(self, ctx:CobolBasicParser.DataItemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#picClause.
    def visitPicClause(self, ctx:CobolBasicParser.PicClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#procedureDivision.
    def visitProcedureDivision(self, ctx:CobolBasicParser.ProcedureDivisionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#statement.
    def visitStatement(self, ctx:CobolBasicParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#displayStmt.
    def visitDisplayStmt(self, ctx:CobolBasicParser.DisplayStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#acceptStmt.
    def visitAcceptStmt(self, ctx:CobolBasicParser.AcceptStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#exprList.
    def visitExprList(self, ctx:CobolBasicParser.ExprListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#moveStmt.
    def visitMoveStmt(self, ctx:CobolBasicParser.MoveStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#addStmt.
    def visitAddStmt(self, ctx:CobolBasicParser.AddStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#computeStmt.
    def visitComputeStmt(self, ctx:CobolBasicParser.ComputeStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#ifStmt.
    def visitIfStmt(self, ctx:CobolBasicParser.IfStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#performUntilStmt.
    def visitPerformUntilStmt(self, ctx:CobolBasicParser.PerformUntilStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#condition.
    def visitCondition(self, ctx:CobolBasicParser.ConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#relOp.
    def visitRelOp(self, ctx:CobolBasicParser.RelOpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CobolBasicParser#expr.
    def visitExpr(self, ctx:CobolBasicParser.ExprContext):
        return self.visitChildren(ctx)



del CobolBasicParser