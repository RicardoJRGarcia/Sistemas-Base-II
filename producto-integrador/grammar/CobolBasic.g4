grammar CobolBasic;

program
    : identificationDivision dataDivision? procedureDivision EOF
    ;

identificationDivision
    : IDENTIFICATION DIVISION DOT PROGRAM_ID DOT IDENTIFIER DOT
    ;

dataDivision
    : DATA DIVISION DOT (WORKING_STORAGE SECTION DOT)? dataItem*
    ;

dataItem
    : LEVEL_NUMBER IDENTIFIER PIC picClause DOT
    ;

picClause
    : NINE (LPAREN (INT | NUMBER) RPAREN)?
    | X_CHAR (LPAREN (INT | NUMBER) RPAREN)?
    ;

procedureDivision
    : PROCEDURE DIVISION DOT statement*
    ;

statement
    : displayStmt
    | acceptStmt
    | moveStmt
    | addStmt
    | computeStmt
    | ifStmt
    | performUntilStmt
    ;

displayStmt
    : DISPLAY exprList DOT
    ;

acceptStmt
    : ACCEPT IDENTIFIER DOT
    ;

exprList
    : expr (COMMA? expr)*
    ;

moveStmt
    : MOVE expr TO IDENTIFIER DOT
    ;

addStmt
    : ADD expr TO IDENTIFIER DOT
    ;

computeStmt
    : COMPUTE IDENTIFIER ASSIGN expr DOT
    ;

ifStmt
    : IF condition THEN? statement+ (ELSE statement+)? END_IF DOT
    ;

performUntilStmt
    : PERFORM UNTIL condition statement+ END_PERFORM DOT
    ;

condition
    : expr relOp expr
    ;

relOp
    : GT | LT | GE | LE | ASSIGN | EQ_OP | NE
    ;

expr
    : LPAREN expr RPAREN
    | expr (MUL | DIV) expr
    | expr (PLUS | MINUS) expr
    | NUMBER
    | INT
    | STRING
    | IDENTIFIER
    ;

// Keywords (case-insensitive)
IDENTIFICATION : I D E N T I F I C A T I O N ;
DIVISION       : D I V I S I O N ;
PROGRAM_ID     : P R O G R A M MINUS I D ;
DATA           : D A T A ;
WORKING_STORAGE: W O R K I N G MINUS S T O R A G E ;
SECTION        : S E C T I O N ;
PIC            : P I C ;
PROCEDURE      : P R O C E D U R E ;
DISPLAY        : D I S P L A Y ;
ACCEPT         : A C C E P T ;
MOVE           : M O V E ;
TO             : T O ;
ADD            : A D D ;
COMPUTE        : C O M P U T E ;
IF             : I F ;
THEN           : T H E N ;
ELSE           : E L S E ;
END_IF         : E N D MINUS I F ;
PERFORM        : P E R F O R M ;
UNTIL          : U N T I L ;
END_PERFORM    : E N D MINUS P E R F O R M ;

NINE           : '9'+ ;
X_CHAR         : 'X'+ ;

ASSIGN : '=' ;
EQ_OP  : '==' ;
PLUS   : '+' ;
MINUS  : '-' ;
MUL    : '*' ;
DIV    : '/' ;
GE     : '>=' ;
LE     : '<=' ;
GT     : '>' ;
LT     : '<' ;
NE     : '!=' | '<>' ;

DOT    : '.' ;
COMMA  : ',' ;
LPAREN : '(' ;
RPAREN : ')' ;

IDENTIFIER   : [A-Za-z][A-Za-z0-9-]* ;
LEVEL_NUMBER : '01' | '77' | [0-4][0-9] ;
NUMBER       : [0-9]+ ('.' [0-9]+)? ;
INT          : [0-9]+ ;
STRING       : '"' (~["\r\n])* '"' | '\'' (~['\r\n])* '\'' ;

WS      : [ \t\r\n]+ -> skip ;
COMMENT : '*>'.*? '\r'? '\n' -> skip ;

fragment A : [aA] ; fragment B : [bB] ; fragment C : [cC] ; fragment D : [dD] ;
fragment E : [eE] ; fragment F : [fF] ; fragment G : [gG] ; fragment H : [hH] ;
fragment I : [iI] ; fragment J : [jJ] ; fragment K : [kK] ; fragment L : [lL] ;
fragment M : [mM] ; fragment N : [nN] ; fragment O : [oO] ; fragment P : [pP] ;
fragment Q : [qQ] ; fragment R : [rR] ; fragment S : [sS] ; fragment T : [tT] ;
fragment U : [uU] ; fragment V : [vV] ; fragment W : [wW] ; fragment X : [xX] ;
fragment Y : [yY] ; fragment Z : [zZ] ;


















