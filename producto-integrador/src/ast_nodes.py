from dataclasses import dataclass, field


@dataclass
class ASTNode:
    line: int = 0
    column: int = 0


@dataclass
class DataItem(ASTNode):
    level: int = 1
    name: str = ""
    pic_raw: str = ""
    inferred_type: str = "int"
    size: int = 1


@dataclass
class Statement(ASTNode):
    pass


@dataclass
class Expr(ASTNode):
    pass


@dataclass
class LiteralExpr(Expr):
    value: int | float | str = 0
    literal_type: str = "int"


@dataclass
class VarExpr(Expr):
    name: str = ""


@dataclass
class BinaryExpr(Expr):
    op: str = ""
    left: Expr = field(default_factory=Expr)
    right: Expr = field(default_factory=Expr)


@dataclass
class Condition(ASTNode):
    op: str = ""
    left: Expr = field(default_factory=Expr)
    right: Expr = field(default_factory=Expr)


@dataclass
class DisplayStmt(Statement):
    items: list[Expr] = field(default_factory=list)


@dataclass
class AcceptStmt(Statement):
    target: str = ""


@dataclass
class MoveStmt(Statement):
    source: Expr = field(default_factory=Expr)
    target: str = ""


@dataclass
class AddStmt(Statement):
    operand: Expr = field(default_factory=Expr)
    target: str = ""


@dataclass
class ComputeStmt(Statement):
    target: str = ""
    expression: Expr = field(default_factory=Expr)


@dataclass
class IfStmt(Statement):
    condition: Condition = field(default_factory=Condition)
    then_body: list[Statement] = field(default_factory=list)
    else_body: list[Statement] = field(default_factory=list)


@dataclass
class PerformUntilStmt(Statement):
    condition: Condition = field(default_factory=Condition)
    body: list[Statement] = field(default_factory=list)


@dataclass
class Program(ASTNode):
    program_id: str = ""
    declarations: list[DataItem] = field(default_factory=list)
    statements: list[Statement] = field(default_factory=list)