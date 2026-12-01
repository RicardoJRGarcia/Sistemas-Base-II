from ast_nodes import (
    AcceptStmt,
    AddStmt,
    ASTNode,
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
from errors import CompilerError
from symbol_table import Symbol, SymbolTable


class SemanticAnalyzer:
    def __init__(self):
        self.symbol_table = SymbolTable()
        self.errors: list[CompilerError] = []

    def _add_error(self, node: ASTNode, message: str):
        self.errors.append(
            CompilerError(
                phase="SEMANTIC",
                line=node.line,
                column=node.column,
                message=message,
            )
        )

    def analyze(self, program: Program) -> Program:
        for decl in program.declarations:
            self._visit_data_item(decl)
        for stmt in program.statements:
            self._visit_statement(stmt)
        return program

    def _visit_data_item(self, item: DataItem):
        symbol = Symbol(
            name=item.name,
            data_type=item.inferred_type,
            pic_raw=item.pic_raw,
            size=item.size,
            line=item.line,
        )
        if not self.symbol_table.declare(symbol):
            self._add_error(item, f"Variable '{item.name}' is already declared.")

    def _visit_statement(self, stmt: Statement):
        if isinstance(stmt, DisplayStmt):
            for expr in stmt.items:
                self._infer_expr_type(expr)

        elif isinstance(stmt, AcceptStmt):
            if self.symbol_table.lookup(stmt.target) is None:
                self._add_error(stmt, f"Variable '{stmt.target}' not declared.")

        elif isinstance(stmt, MoveStmt):
            src_type = self._infer_expr_type(stmt.source)
            dest_sym = self.symbol_table.lookup(stmt.target)
            if dest_sym is None:
                self._add_error(stmt, f"Variable '{stmt.target}' not declared.")
                return
            if src_type != "unknown" and not self._is_assignable(dest_sym.data_type, src_type):
                self._add_error(
                    stmt,
                    f"Type mismatch in MOVE: cannot assign '{src_type}' to '{dest_sym.name}' ({dest_sym.data_type}).",
                )

        elif isinstance(stmt, AddStmt):
            op_type = self._infer_expr_type(stmt.operand)
            dest_sym = self.symbol_table.lookup(stmt.target)
            if dest_sym is None:
                self._add_error(stmt, f"Variable '{stmt.target}' not declared.")
                return
            if op_type == "str" or dest_sym.data_type == "str":
                self._add_error(
                    stmt,
                    f"Type error in ADD: operands must be numeric (got '{op_type}' and '{dest_sym.data_type}').",
                )

        elif isinstance(stmt, ComputeStmt):
            dest_sym = self.symbol_table.lookup(stmt.target)
            expr_type = self._infer_expr_type(stmt.expression)
            if dest_sym is None:
                self._add_error(stmt, f"Variable '{stmt.target}' not declared.")
                return
            if expr_type != "unknown" and not self._is_assignable(dest_sym.data_type, expr_type):
                self._add_error(
                    stmt,
                    f"Type mismatch in COMPUTE: cannot assign '{expr_type}' to '{dest_sym.name}' ({dest_sym.data_type}).",
                )

        elif isinstance(stmt, IfStmt):
            self._check_condition(stmt.condition)
            for inner in stmt.then_body:
                self._visit_statement(inner)
            for inner in stmt.else_body:
                self._visit_statement(inner)

        elif isinstance(stmt, PerformUntilStmt):
            self._check_condition(stmt.condition)
            for inner in stmt.body:
                self._visit_statement(inner)

    def _check_condition(self, cond: Condition):
        left_type = self._infer_expr_type(cond.left)
        right_type = self._infer_expr_type(cond.right)
        if "unknown" in (left_type, right_type):
            return

        numeric = {"int", "float"}
        compatible = (left_type in numeric and right_type in numeric) or (
            left_type == right_type == "str"
        )
        if not compatible:
            self._add_error(cond, f"Cannot compare '{left_type}' with '{right_type}'.")

    def _infer_expr_type(self, expr: Expr) -> str:
        if isinstance(expr, LiteralExpr):
            return expr.literal_type

        if isinstance(expr, VarExpr):
            sym = self.symbol_table.lookup(expr.name)
            if sym is None:
                self._add_error(expr, f"Variable '{expr.name}' not declared.")
                return "unknown"
            return sym.data_type

        if isinstance(expr, BinaryExpr):
            left_type = self._infer_expr_type(expr.left)
            right_type = self._infer_expr_type(expr.right)
            if "unknown" in (left_type, right_type):
                return "unknown"
            if left_type == "str" or right_type == "str":
                self._add_error(
                    expr,
                    f"Invalid arithmetic operation '{expr.op}' between '{left_type}' and '{right_type}'.",
                )
                return "unknown"
            return "float" if "float" in (left_type, right_type) else "int"

        return "unknown"

    @staticmethod
    def _is_assignable(target_type: str, source_type: str) -> bool:
        if target_type == source_type:
            return True
        if target_type in ("int", "float") and source_type in ("int", "float"):
            return True
        return False