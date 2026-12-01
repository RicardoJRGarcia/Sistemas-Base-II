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


class PythonCodeGenerator:
    def __init__(self):
        self.lines: list[str] = []
        self.indent_level: int = 0
        self.var_types: dict[str, str] = {}

    def _emit(self, line: str):
        indent = "    " * self.indent_level
        self.lines.append(f"{indent}{line}")

    @staticmethod
    def _py_ident(cobol_name: str) -> str:
        return cobol_name.upper().replace("-", "_")

    def generate(self, program: Program) -> str:
        self.lines = []
        self.indent_level = 0
        self.var_types = {}

        self._emit(f"# Código Python generado automáticamente desde COBOL ({program.program_id})")
        self._emit("")

        if program.declarations:
            self._emit("# WORKING-STORAGE SECTION")
            for decl in program.declarations:
                self._emit_declaration(decl)
            self._emit("")

        self._emit("# PROCEDURE DIVISION")
        for stmt in program.statements:
            self._emit_statement(stmt)

        return "\n".join(self.lines) + "\n"

    def _emit_declaration(self, decl: DataItem):
        py_name = self._py_ident(decl.name)
        self.var_types[decl.name.upper()] = decl.inferred_type

        if decl.inferred_type == "str":
            self._emit(f'{py_name} = ""')
        elif decl.inferred_type == "float":
            self._emit(f"{py_name} = 0.0")
        else:
            self._emit(f"{py_name} = 0")

    def _emit_statement(self, stmt: Statement):
        if isinstance(stmt, DisplayStmt):
            args = ", ".join(self._emit_expr(e) for e in stmt.items)
            self._emit(f"print({args})")

        elif isinstance(stmt, AcceptStmt):
            py_name = self._py_ident(stmt.target)
            vtype = self.var_types.get(stmt.target.upper(), "str")
            if vtype == "int":
                self._emit(f"{py_name} = int(input())")
            elif vtype == "float":
                self._emit(f"{py_name} = float(input())")
            else:
                self._emit(f"{py_name} = input()")

        elif isinstance(stmt, MoveStmt):
            py_name = self._py_ident(stmt.target)
            val = self._emit_expr(stmt.source)
            vtype = self.var_types.get(stmt.target.upper(), "int")
            if vtype == "int":
                self._emit(f"{py_name} = int({val})")
            elif vtype == "float":
                self._emit(f"{py_name} = float({val})")
            else:
                self._emit(f"{py_name} = {val}")

        elif isinstance(stmt, AddStmt):
            py_name = self._py_ident(stmt.target)
            operand = self._emit_expr(stmt.operand)
            self._emit(f"{py_name} += {operand}")

        elif isinstance(stmt, ComputeStmt):
            py_name = self._py_ident(stmt.target)
            expr_code = self._emit_expr(stmt.expression)
            self._emit(f"{py_name} = {expr_code}")

        elif isinstance(stmt, IfStmt):
            cond_code = self._emit_condition(stmt.condition)
            self._emit(f"if {cond_code}:")
            self.indent_level += 1
            for inner in stmt.then_body:
                self._emit_statement(inner)
            self.indent_level -= 1

            if stmt.else_body:
                self._emit("else:")
                self.indent_level += 1
                for inner in stmt.else_body:
                    self._emit_statement(inner)
                self.indent_level -= 1

        elif isinstance(stmt, PerformUntilStmt):
            cond_code = self._emit_condition(stmt.condition)
            self._emit(f"while not ({cond_code}):")
            self.indent_level += 1
            for inner in stmt.body:
                self._emit_statement(inner)
            self.indent_level -= 1

    def _emit_condition(self, cond: Condition) -> str:
        left = self._emit_expr(cond.left)
        right = self._emit_expr(cond.right)
        op_map = {
            "=": "==",
            "==": "==",
            "<>": "!=",
            "!=": "!=",
            ">": ">",
            "<": "<",
            ">=": ">=",
            "<=": "<=",
        }
        return f"{left} {op_map.get(cond.op, cond.op)} {right}"

    def _emit_expr(self, expr: Expr) -> str:
        if isinstance(expr, LiteralExpr):
            return repr(expr.value) if isinstance(expr.value, str) else str(expr.value)
        if isinstance(expr, VarExpr):
            return self._py_ident(expr.name)
        if isinstance(expr, BinaryExpr):
            left = self._emit_expr(expr.left)
            right = self._emit_expr(expr.right)
            return f"({left} {expr.op} {right})"
        return ""