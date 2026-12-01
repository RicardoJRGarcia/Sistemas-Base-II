from CobolBasicParser import CobolBasicParser
from CobolBasicVisitor import CobolBasicVisitor
from ast_nodes import (
    AcceptStmt,
    AddStmt,
    BinaryExpr,
    ComputeStmt,
    Condition,
    DataItem,
    DisplayStmt,
    Expr,
    IfStmt,
    LiteralExpr,
    MoveStmt,
    PerformUntilStmt,
    Program,
    Statement,
    VarExpr,
)


class ASTBuilder(CobolBasicVisitor):
    def visitProgram(self, ctx: CobolBasicParser.ProgramContext) -> Program:
        id_tok = ctx.identificationDivision().IDENTIFIER().getSymbol()
        program_id = id_tok.text.upper()

        declarations: list[DataItem] = []
        if ctx.dataDivision() and ctx.dataDivision().dataItem():
            for item_ctx in ctx.dataDivision().dataItem():
                declarations.append(self.visit(item_ctx))

        statements: list[Statement] = []
        if ctx.procedureDivision() and ctx.procedureDivision().statement():
            for stmt_ctx in ctx.procedureDivision().statement():
                stmt = self.visit(stmt_ctx)
                if stmt is not None:
                    statements.append(stmt)

        return Program(
            program_id=program_id,
            declarations=declarations,
            statements=statements,
            line=ctx.start.line,
            column=ctx.start.column,
        )

    def visitDataItem(self, ctx: CobolBasicParser.DataItemContext) -> DataItem:
        ident_tok = ctx.IDENTIFIER().getSymbol()
        level = int(ctx.LEVEL_NUMBER().getText())
        pic_ctx = ctx.picClause()
        pic_raw = pic_ctx.getText().upper()

        size = int(pic_ctx.INT().getText()) if pic_ctx.INT() else len(pic_raw)
        inferred_type = "int" if pic_ctx.NINE() else "str"

        return DataItem(
            level=level,
            name=ident_tok.text.upper(),
            pic_raw=pic_raw,
            inferred_type=inferred_type,
            size=size,
            line=ident_tok.line,
            column=ident_tok.column,
        )

    def visitStatement(self, ctx: CobolBasicParser.StatementContext) -> Statement | None:
        return self.visit(ctx.getChild(0))

    def visitDisplayStmt(self, ctx: CobolBasicParser.DisplayStmtContext) -> DisplayStmt:
        items = [self.visit(e) for e in ctx.exprList().expr()]
        return DisplayStmt(items=items, line=ctx.start.line, column=ctx.start.column)

    def visitAcceptStmt(self, ctx: CobolBasicParser.AcceptStmtContext) -> AcceptStmt:
        tok = ctx.IDENTIFIER().getSymbol()
        return AcceptStmt(target=tok.text.upper(), line=tok.line, column=tok.column)

    def visitMoveStmt(self, ctx: CobolBasicParser.MoveStmtContext) -> MoveStmt:
        dest_tok = ctx.IDENTIFIER().getSymbol()
        return MoveStmt(
            source=self.visit(ctx.expr()),
            target=dest_tok.text.upper(),
            line=ctx.start.line,
            column=ctx.start.column,
        )

    def visitAddStmt(self, ctx: CobolBasicParser.AddStmtContext) -> AddStmt:
        dest_tok = ctx.IDENTIFIER().getSymbol()
        return AddStmt(
            operand=self.visit(ctx.expr()),
            target=dest_tok.text.upper(),
            line=ctx.start.line,
            column=ctx.start.column,
        )

    def visitComputeStmt(self, ctx: CobolBasicParser.ComputeStmtContext) -> ComputeStmt:
        dest_tok = ctx.IDENTIFIER().getSymbol()
        return ComputeStmt(
            target=dest_tok.text.upper(),
            expression=self.visit(ctx.expr()),
            line=ctx.start.line,
            column=ctx.start.column,
        )

    def visitIfStmt(self, ctx: CobolBasicParser.IfStmtContext) -> IfStmt:
        cond = self.visit(ctx.condition())
        else_token = ctx.ELSE()

        then_body: list[Statement] = []
        else_body: list[Statement] = []

        if else_token is None:
            for s in ctx.statement():
                node = self.visit(s)
                if node is not None:
                    then_body.append(node)
        else:
            else_idx = else_token.getSymbol().tokenIndex
            for s in ctx.statement():
                node = self.visit(s)
                if node is None:
                    continue
                if s.start.tokenIndex < else_idx:
                    then_body.append(node)
                else:
                    else_body.append(node)

        return IfStmt(
            condition=cond,
            then_body=then_body,
            else_body=else_body,
            line=ctx.start.line,
            column=ctx.start.column,
        )

    def visitPerformUntilStmt(
        self, ctx: CobolBasicParser.PerformUntilStmtContext
    ) -> PerformUntilStmt:
        cond = self.visit(ctx.condition())
        body = [self.visit(s) for s in ctx.statement() if self.visit(s) is not None]
        return PerformUntilStmt(
            condition=cond,
            body=body,
            line=ctx.start.line,
            column=ctx.start.column,
        )

    def visitCondition(self, ctx: CobolBasicParser.ConditionContext) -> Condition:
        op_tok = ctx.relOp().start
        return Condition(
            op=ctx.relOp().getText(),
            left=self.visit(ctx.expr(0)),
            right=self.visit(ctx.expr(1)),
            line=op_tok.line,
            column=op_tok.column,
        )

    def visitExpr(self, ctx: CobolBasicParser.ExprContext) -> Expr:
        if ctx.NUMBER():
            tok = ctx.NUMBER().getSymbol()
            raw = tok.text
            return LiteralExpr(
                value=float(raw) if "." in raw else int(raw),
                literal_type="float" if "." in raw else "int",
                line=tok.line,
                column=tok.column,
            )

        if ctx.STRING():
            tok = ctx.STRING().getSymbol()
            return LiteralExpr(
                value=tok.text,
                literal_type="str",
                line=tok.line,
                column=tok.column,
            )

        if ctx.IDENTIFIER():
            tok = ctx.IDENTIFIER().getSymbol()
            return VarExpr(name=tok.text.upper(), line=tok.line, column=tok.column)

        if ctx.LPAREN():
            return self.visit(ctx.expr(0))

        op_tok = ctx.getChild(1).getSymbol()
        return BinaryExpr(
            op=op_tok.text,
            left=self.visit(ctx.expr(0)),
            right=self.visit(ctx.expr(1)),
            line=op_tok.line,
            column=op_tok.column,
        )