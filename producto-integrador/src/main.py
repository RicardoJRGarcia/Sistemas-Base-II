import subprocess
import sys
from pathlib import Path
from antlr4 import CommonTokenStream, FileStream
from antlr4.error.ErrorListener import ErrorListener

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "generated"))
sys.path.insert(0, str(ROOT_DIR / "src"))

from CobolBasicLexer import CobolBasicLexer
from CobolBasicParser import CobolBasicParser
from ast_builder import ASTBuilder
from codegen import PythonCodeGenerator
from errors import CompilerError
from semantic_analyzer import SemanticAnalyzer


class SyntaxErrorCollector(ErrorListener):
    def __init__(self):
        super().__init__()
        self.errors: list[CompilerError] = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append(
            CompilerError(phase="PARSER", line=line, column=column, message=msg)
        )


def compile_cobol(
    input_path: Path, output_path: Path | None = None, run_after: bool = False
) -> bool:
    if not input_path.exists():
        print(f"[ERROR] Archivo no encontrado: {input_path}")
        return False

    input_stream = FileStream(str(input_path), encoding="utf-8")
    lexer = CobolBasicLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = CobolBasicParser(token_stream)

    error_listener = SyntaxErrorCollector()
    parser.removeErrorListeners()
    parser.addErrorListener(error_listener)

    parse_tree = parser.program()
    if error_listener.errors:
        for err in error_listener.errors:
            print(err)
        return False

    ast = ASTBuilder().visit(parse_tree)

    analyzer = SemanticAnalyzer()
    analyzer.analyze(ast)
    if analyzer.errors:
        for err in analyzer.errors:
            print(err)
        return False

    generator = PythonCodeGenerator()
    python_code = generator.generate(ast)

    target_py = output_path or input_path.with_suffix(".py")
    target_py.write_text(python_code, encoding="utf-8")
    print(f"[OK] Código Python generado en: {target_py}")

    if run_after:
        print("--- Salida de ejecución ---")
        result = subprocess.run([sys.executable, str(target_py)], check=False)
        if result.returncode != 0:
            print(f"[RUNTIME] El programa finalizó con código {result.returncode}")
            return False

    return True


def main():
    args = sys.argv[1:]
    run_flag = "--run" in args
    positional = [a for a in args if not a.startswith("--")]

    if not positional:
        print("Uso: python src/main.py <archivo.cbl> [salida.py] [--run]")
        sys.exit(1)

    input_file = Path(positional[0])
    output_file = Path(positional[1]) if len(positional) >= 2 else None
    sys.exit(0 if compile_cobol(input_file, output_file, run_after=run_flag) else 1)


if __name__ == "__main__":
    main()