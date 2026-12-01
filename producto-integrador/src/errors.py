from dataclasses import dataclass


@dataclass
class CompilerError:
    phase: str
    line: int
    column: int
    message: str

    def __str__(self) -> str:
        return f"[{self.phase}] Line {self.line}, Column {self.column}: {self.message}"