Transpilador COBOL a Python

Información del Curso
Materia: Programación de Sistemas de Base 2
Institución: Universidad Autónoma de Tamaulipas
Semestre 2026-3
Profesor: Muñoz Quintero Dante Adolfo

Integrantes

Rosales García Ricardo Javier

Descripción del Lenguaje
COBOL TO PYTHON es un subconjunto estructurado de COBOL orientado a declaraciones de datos 
en `WORKING-STORAGE SECTION` (`PIC 9` / `PIC X`) y sentencias 
en `PROCEDURE DIVISION` (`DISPLAY`, `ACCEPT`, `MOVE`, `ADD`, `COMPUTE`, `IF/ELSE`, `PERFORM UNTIL`). 


Ejemplo:
IDENTIFICATION DIVISION.
PROGRAM-ID. CONTADOR-EJEMPLO.
DATA DIVISION.
WORKING-STORAGE SECTION.
01 WS-CONTADOR PIC 9(2).
PROCEDURE DIVISION.
    MOVE 0 TO WS-CONTADOR.
    PERFORM UNTIL WS-CONTADOR = 5
        ADD 1 TO WS-CONTADOR.
        DISPLAY WS-CONTADOR.
    END-PERFORM.

Fases del Compilador
Fases del Compilador
Lexer (2026-1) — Tokenización léxica a partir de CobolBasic.g4

Parser (2026-3) — Análisis sintáctico y construcción del AST (ASTBuilder + ast_nodes.py)

Análisis Semántico (2026-3) — Validación de variables, tipos (PIC 9 / PIC X) y referencias

Generación / Ejecución (2026-3) — Emisión de código Python (PythonCodeGenerator) y ejecución de salida


Requisitos
Python 3.12+
Runtime de ANTLR4 para Python (antlr4-python3-runtime) y Java

Clonar repositorio
git clone [https://github.com/](https://github.com/)[tu-usuario-o-equipo]/cobol-to-python-transpiler.git
cd cobol-to-python-transpiler

Ejecutar un programa COBOL y generar su equivalente en Python
python src/main.py tests/valid/contador.cbl

cobol-to-python-transpiler/
├── grammar/           # Gramática formal CobolBasic.g4
├── generated/         # Archivos generados por ANTLR (Lexer, Parser, Visitor)
├── src/               # Código fuente (ast_nodes.py, ast_builder.py, codegen.py, main.py)
├── tests/             # Casos de prueba (valid/, invalid/, test_runner.py)
└── docs/              # Documentación técnica y entregable PDF

Tokens Reconocidos
Keywords: IDENTIFICATION, DIVISION, PROGRAM-ID, DATA, WORKING-STORAGE, SECTION, 
PROCEDURE, DISPLAY, ACCEPT, MOVE, TO, ADD, COMPUTE, IF, ELSE, END-IF, PERFORM, UNTIL, END-PERFORM

Operadores: +, -, *, /, =, ==, <>, !=, >, <, >=, <=

Delimitadores: ., (, )

Literales y cláusulas: números (int/float), cadenas (STRING), cláusulas PIC (9, X), identificadores (IDENTIFIER)

Reportes de Error
El transpilador centraliza los errores con ubicación exacta (fase, línea, columna) y descripción:

[LEXER] Línea 3, Columna 14: Token o carácter no reconocido
[PARSER] Línea 8, Columna 22: Se esperaba '.' al final de la sentencia
[SEMANTIC] Línea 11, Columna 10: Variable 'WS-TOTAL' no declarada en WORKING-STORAGE SECTION
[RUNTIME] Línea 14: División por cero durante la ejecución del código generado
