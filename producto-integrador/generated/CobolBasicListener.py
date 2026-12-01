# Generated from grammar\CobolBasic.g4 by ANTLR 4.11.1
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .CobolBasicParser import CobolBasicParser
else:
    from CobolBasicParser import CobolBasicParser

# This class defines a complete listener for a parse tree produced by CobolBasicParser.
class CobolBasicListener(ParseTreeListener):

    # Enter a parse tree produced by CobolBasicParser#program.
    def enterProgram(self, ctx:CobolBasicParser.ProgramContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#program.
    def exitProgram(self, ctx:CobolBasicParser.ProgramContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#identificationDivision.
    def enterIdentificationDivision(self, ctx:CobolBasicParser.IdentificationDivisionContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#identificationDivision.
    def exitIdentificationDivision(self, ctx:CobolBasicParser.IdentificationDivisionContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#dataDivision.
    def enterDataDivision(self, ctx:CobolBasicParser.DataDivisionContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#dataDivision.
    def exitDataDivision(self, ctx:CobolBasicParser.DataDivisionContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#dataItem.
    def enterDataItem(self, ctx:CobolBasicParser.DataItemContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#dataItem.
    def exitDataItem(self, ctx:CobolBasicParser.DataItemContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#picClause.
    def enterPicClause(self, ctx:CobolBasicParser.PicClauseContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#picClause.
    def exitPicClause(self, ctx:CobolBasicParser.PicClauseContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#procedureDivision.
    def enterProcedureDivision(self, ctx:CobolBasicParser.ProcedureDivisionContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#procedureDivision.
    def exitProcedureDivision(self, ctx:CobolBasicParser.ProcedureDivisionContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#statement.
    def enterStatement(self, ctx:CobolBasicParser.StatementContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#statement.
    def exitStatement(self, ctx:CobolBasicParser.StatementContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#displayStmt.
    def enterDisplayStmt(self, ctx:CobolBasicParser.DisplayStmtContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#displayStmt.
    def exitDisplayStmt(self, ctx:CobolBasicParser.DisplayStmtContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#acceptStmt.
    def enterAcceptStmt(self, ctx:CobolBasicParser.AcceptStmtContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#acceptStmt.
    def exitAcceptStmt(self, ctx:CobolBasicParser.AcceptStmtContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#exprList.
    def enterExprList(self, ctx:CobolBasicParser.ExprListContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#exprList.
    def exitExprList(self, ctx:CobolBasicParser.ExprListContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#moveStmt.
    def enterMoveStmt(self, ctx:CobolBasicParser.MoveStmtContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#moveStmt.
    def exitMoveStmt(self, ctx:CobolBasicParser.MoveStmtContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#addStmt.
    def enterAddStmt(self, ctx:CobolBasicParser.AddStmtContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#addStmt.
    def exitAddStmt(self, ctx:CobolBasicParser.AddStmtContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#computeStmt.
    def enterComputeStmt(self, ctx:CobolBasicParser.ComputeStmtContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#computeStmt.
    def exitComputeStmt(self, ctx:CobolBasicParser.ComputeStmtContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#ifStmt.
    def enterIfStmt(self, ctx:CobolBasicParser.IfStmtContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#ifStmt.
    def exitIfStmt(self, ctx:CobolBasicParser.IfStmtContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#performUntilStmt.
    def enterPerformUntilStmt(self, ctx:CobolBasicParser.PerformUntilStmtContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#performUntilStmt.
    def exitPerformUntilStmt(self, ctx:CobolBasicParser.PerformUntilStmtContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#condition.
    def enterCondition(self, ctx:CobolBasicParser.ConditionContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#condition.
    def exitCondition(self, ctx:CobolBasicParser.ConditionContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#relOp.
    def enterRelOp(self, ctx:CobolBasicParser.RelOpContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#relOp.
    def exitRelOp(self, ctx:CobolBasicParser.RelOpContext):
        pass


    # Enter a parse tree produced by CobolBasicParser#expr.
    def enterExpr(self, ctx:CobolBasicParser.ExprContext):
        pass

    # Exit a parse tree produced by CobolBasicParser#expr.
    def exitExpr(self, ctx:CobolBasicParser.ExprContext):
        pass



del CobolBasicParser