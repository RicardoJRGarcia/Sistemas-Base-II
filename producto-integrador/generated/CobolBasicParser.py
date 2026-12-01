# Generated from grammar\CobolBasic.g4 by ANTLR 4.11.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,45,200,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,1,0,1,0,3,0,39,8,0,1,0,1,
        0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,1,2,1,2,1,2,1,2,1,2,3,
        2,58,8,2,1,2,5,2,61,8,2,10,2,12,2,64,9,2,1,3,1,3,1,3,1,3,1,3,1,3,
        1,4,1,4,1,4,1,4,3,4,76,8,4,1,4,1,4,1,4,1,4,3,4,82,8,4,3,4,84,8,4,
        1,5,1,5,1,5,1,5,5,5,90,8,5,10,5,12,5,93,9,5,1,6,1,6,1,6,1,6,1,6,
        1,6,1,6,3,6,102,8,6,1,7,1,7,1,7,1,7,1,8,1,8,1,8,1,8,1,9,1,9,3,9,
        114,8,9,1,9,5,9,117,8,9,10,9,12,9,120,9,9,1,10,1,10,1,10,1,10,1,
        10,1,10,1,11,1,11,1,11,1,11,1,11,1,11,1,12,1,12,1,12,1,12,1,12,1,
        12,1,13,1,13,1,13,3,13,143,8,13,1,13,4,13,146,8,13,11,13,12,13,147,
        1,13,1,13,4,13,152,8,13,11,13,12,13,153,3,13,156,8,13,1,13,1,13,
        1,13,1,14,1,14,1,14,1,14,4,14,165,8,14,11,14,12,14,166,1,14,1,14,
        1,14,1,15,1,15,1,15,1,15,1,16,1,16,1,17,1,17,1,17,1,17,1,17,1,17,
        1,17,1,17,1,17,3,17,187,8,17,1,17,1,17,1,17,1,17,1,17,1,17,5,17,
        195,8,17,10,17,12,17,198,9,17,1,17,0,1,34,18,0,2,4,6,8,10,12,14,
        16,18,20,22,24,26,28,30,32,34,0,4,1,0,41,42,2,0,24,25,30,34,1,0,
        28,29,1,0,26,27,207,0,36,1,0,0,0,2,43,1,0,0,0,4,51,1,0,0,0,6,65,
        1,0,0,0,8,83,1,0,0,0,10,85,1,0,0,0,12,101,1,0,0,0,14,103,1,0,0,0,
        16,107,1,0,0,0,18,111,1,0,0,0,20,121,1,0,0,0,22,127,1,0,0,0,24,133,
        1,0,0,0,26,139,1,0,0,0,28,160,1,0,0,0,30,171,1,0,0,0,32,175,1,0,
        0,0,34,186,1,0,0,0,36,38,3,2,1,0,37,39,3,4,2,0,38,37,1,0,0,0,38,
        39,1,0,0,0,39,40,1,0,0,0,40,41,3,10,5,0,41,42,5,0,0,1,42,1,1,0,0,
        0,43,44,5,1,0,0,44,45,5,2,0,0,45,46,5,35,0,0,46,47,5,3,0,0,47,48,
        5,35,0,0,48,49,5,39,0,0,49,50,5,35,0,0,50,3,1,0,0,0,51,52,5,4,0,
        0,52,53,5,2,0,0,53,57,5,35,0,0,54,55,5,5,0,0,55,56,5,6,0,0,56,58,
        5,35,0,0,57,54,1,0,0,0,57,58,1,0,0,0,58,62,1,0,0,0,59,61,3,6,3,0,
        60,59,1,0,0,0,61,64,1,0,0,0,62,60,1,0,0,0,62,63,1,0,0,0,63,5,1,0,
        0,0,64,62,1,0,0,0,65,66,5,40,0,0,66,67,5,39,0,0,67,68,5,7,0,0,68,
        69,3,8,4,0,69,70,5,35,0,0,70,7,1,0,0,0,71,75,5,22,0,0,72,73,5,37,
        0,0,73,74,7,0,0,0,74,76,5,38,0,0,75,72,1,0,0,0,75,76,1,0,0,0,76,
        84,1,0,0,0,77,81,5,23,0,0,78,79,5,37,0,0,79,80,7,0,0,0,80,82,5,38,
        0,0,81,78,1,0,0,0,81,82,1,0,0,0,82,84,1,0,0,0,83,71,1,0,0,0,83,77,
        1,0,0,0,84,9,1,0,0,0,85,86,5,8,0,0,86,87,5,2,0,0,87,91,5,35,0,0,
        88,90,3,12,6,0,89,88,1,0,0,0,90,93,1,0,0,0,91,89,1,0,0,0,91,92,1,
        0,0,0,92,11,1,0,0,0,93,91,1,0,0,0,94,102,3,14,7,0,95,102,3,16,8,
        0,96,102,3,20,10,0,97,102,3,22,11,0,98,102,3,24,12,0,99,102,3,26,
        13,0,100,102,3,28,14,0,101,94,1,0,0,0,101,95,1,0,0,0,101,96,1,0,
        0,0,101,97,1,0,0,0,101,98,1,0,0,0,101,99,1,0,0,0,101,100,1,0,0,0,
        102,13,1,0,0,0,103,104,5,9,0,0,104,105,3,18,9,0,105,106,5,35,0,0,
        106,15,1,0,0,0,107,108,5,10,0,0,108,109,5,39,0,0,109,110,5,35,0,
        0,110,17,1,0,0,0,111,118,3,34,17,0,112,114,5,36,0,0,113,112,1,0,
        0,0,113,114,1,0,0,0,114,115,1,0,0,0,115,117,3,34,17,0,116,113,1,
        0,0,0,117,120,1,0,0,0,118,116,1,0,0,0,118,119,1,0,0,0,119,19,1,0,
        0,0,120,118,1,0,0,0,121,122,5,11,0,0,122,123,3,34,17,0,123,124,5,
        12,0,0,124,125,5,39,0,0,125,126,5,35,0,0,126,21,1,0,0,0,127,128,
        5,13,0,0,128,129,3,34,17,0,129,130,5,12,0,0,130,131,5,39,0,0,131,
        132,5,35,0,0,132,23,1,0,0,0,133,134,5,14,0,0,134,135,5,39,0,0,135,
        136,5,24,0,0,136,137,3,34,17,0,137,138,5,35,0,0,138,25,1,0,0,0,139,
        140,5,15,0,0,140,142,3,30,15,0,141,143,5,16,0,0,142,141,1,0,0,0,
        142,143,1,0,0,0,143,145,1,0,0,0,144,146,3,12,6,0,145,144,1,0,0,0,
        146,147,1,0,0,0,147,145,1,0,0,0,147,148,1,0,0,0,148,155,1,0,0,0,
        149,151,5,17,0,0,150,152,3,12,6,0,151,150,1,0,0,0,152,153,1,0,0,
        0,153,151,1,0,0,0,153,154,1,0,0,0,154,156,1,0,0,0,155,149,1,0,0,
        0,155,156,1,0,0,0,156,157,1,0,0,0,157,158,5,18,0,0,158,159,5,35,
        0,0,159,27,1,0,0,0,160,161,5,19,0,0,161,162,5,20,0,0,162,164,3,30,
        15,0,163,165,3,12,6,0,164,163,1,0,0,0,165,166,1,0,0,0,166,164,1,
        0,0,0,166,167,1,0,0,0,167,168,1,0,0,0,168,169,5,21,0,0,169,170,5,
        35,0,0,170,29,1,0,0,0,171,172,3,34,17,0,172,173,3,32,16,0,173,174,
        3,34,17,0,174,31,1,0,0,0,175,176,7,1,0,0,176,33,1,0,0,0,177,178,
        6,17,-1,0,178,179,5,37,0,0,179,180,3,34,17,0,180,181,5,38,0,0,181,
        187,1,0,0,0,182,187,5,41,0,0,183,187,5,42,0,0,184,187,5,43,0,0,185,
        187,5,39,0,0,186,177,1,0,0,0,186,182,1,0,0,0,186,183,1,0,0,0,186,
        184,1,0,0,0,186,185,1,0,0,0,187,196,1,0,0,0,188,189,10,6,0,0,189,
        190,7,2,0,0,190,195,3,34,17,7,191,192,10,5,0,0,192,193,7,3,0,0,193,
        195,3,34,17,6,194,188,1,0,0,0,194,191,1,0,0,0,195,198,1,0,0,0,196,
        194,1,0,0,0,196,197,1,0,0,0,197,35,1,0,0,0,198,196,1,0,0,0,18,38,
        57,62,75,81,83,91,101,113,118,142,147,153,155,166,186,194,196
    ]

class CobolBasicParser ( Parser ):

    grammarFileName = "CobolBasic.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'='", "'=='", "'+'", "'-'", "'*'", "'/'", "'>='", 
                     "'<='", "'>'", "'<'", "<INVALID>", "'.'", "','", "'('", 
                     "')'" ]

    symbolicNames = [ "<INVALID>", "IDENTIFICATION", "DIVISION", "PROGRAM_ID", 
                      "DATA", "WORKING_STORAGE", "SECTION", "PIC", "PROCEDURE", 
                      "DISPLAY", "ACCEPT", "MOVE", "TO", "ADD", "COMPUTE", 
                      "IF", "THEN", "ELSE", "END_IF", "PERFORM", "UNTIL", 
                      "END_PERFORM", "NINE", "X_CHAR", "ASSIGN", "EQ_OP", 
                      "PLUS", "MINUS", "MUL", "DIV", "GE", "LE", "GT", "LT", 
                      "NE", "DOT", "COMMA", "LPAREN", "RPAREN", "IDENTIFIER", 
                      "LEVEL_NUMBER", "NUMBER", "INT", "STRING", "WS", "COMMENT" ]

    RULE_program = 0
    RULE_identificationDivision = 1
    RULE_dataDivision = 2
    RULE_dataItem = 3
    RULE_picClause = 4
    RULE_procedureDivision = 5
    RULE_statement = 6
    RULE_displayStmt = 7
    RULE_acceptStmt = 8
    RULE_exprList = 9
    RULE_moveStmt = 10
    RULE_addStmt = 11
    RULE_computeStmt = 12
    RULE_ifStmt = 13
    RULE_performUntilStmt = 14
    RULE_condition = 15
    RULE_relOp = 16
    RULE_expr = 17

    ruleNames =  [ "program", "identificationDivision", "dataDivision", 
                   "dataItem", "picClause", "procedureDivision", "statement", 
                   "displayStmt", "acceptStmt", "exprList", "moveStmt", 
                   "addStmt", "computeStmt", "ifStmt", "performUntilStmt", 
                   "condition", "relOp", "expr" ]

    EOF = Token.EOF
    IDENTIFICATION=1
    DIVISION=2
    PROGRAM_ID=3
    DATA=4
    WORKING_STORAGE=5
    SECTION=6
    PIC=7
    PROCEDURE=8
    DISPLAY=9
    ACCEPT=10
    MOVE=11
    TO=12
    ADD=13
    COMPUTE=14
    IF=15
    THEN=16
    ELSE=17
    END_IF=18
    PERFORM=19
    UNTIL=20
    END_PERFORM=21
    NINE=22
    X_CHAR=23
    ASSIGN=24
    EQ_OP=25
    PLUS=26
    MINUS=27
    MUL=28
    DIV=29
    GE=30
    LE=31
    GT=32
    LT=33
    NE=34
    DOT=35
    COMMA=36
    LPAREN=37
    RPAREN=38
    IDENTIFIER=39
    LEVEL_NUMBER=40
    NUMBER=41
    INT=42
    STRING=43
    WS=44
    COMMENT=45

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.11.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identificationDivision(self):
            return self.getTypedRuleContext(CobolBasicParser.IdentificationDivisionContext,0)


        def procedureDivision(self):
            return self.getTypedRuleContext(CobolBasicParser.ProcedureDivisionContext,0)


        def EOF(self):
            return self.getToken(CobolBasicParser.EOF, 0)

        def dataDivision(self):
            return self.getTypedRuleContext(CobolBasicParser.DataDivisionContext,0)


        def getRuleIndex(self):
            return CobolBasicParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = CobolBasicParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 36
            self.identificationDivision()
            self.state = 38
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==4:
                self.state = 37
                self.dataDivision()


            self.state = 40
            self.procedureDivision()
            self.state = 41
            self.match(CobolBasicParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdentificationDivisionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFICATION(self):
            return self.getToken(CobolBasicParser.IDENTIFICATION, 0)

        def DIVISION(self):
            return self.getToken(CobolBasicParser.DIVISION, 0)

        def DOT(self, i:int=None):
            if i is None:
                return self.getTokens(CobolBasicParser.DOT)
            else:
                return self.getToken(CobolBasicParser.DOT, i)

        def PROGRAM_ID(self):
            return self.getToken(CobolBasicParser.PROGRAM_ID, 0)

        def IDENTIFIER(self):
            return self.getToken(CobolBasicParser.IDENTIFIER, 0)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_identificationDivision

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdentificationDivision" ):
                listener.enterIdentificationDivision(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdentificationDivision" ):
                listener.exitIdentificationDivision(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdentificationDivision" ):
                return visitor.visitIdentificationDivision(self)
            else:
                return visitor.visitChildren(self)




    def identificationDivision(self):

        localctx = CobolBasicParser.IdentificationDivisionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_identificationDivision)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 43
            self.match(CobolBasicParser.IDENTIFICATION)
            self.state = 44
            self.match(CobolBasicParser.DIVISION)
            self.state = 45
            self.match(CobolBasicParser.DOT)
            self.state = 46
            self.match(CobolBasicParser.PROGRAM_ID)
            self.state = 47
            self.match(CobolBasicParser.DOT)
            self.state = 48
            self.match(CobolBasicParser.IDENTIFIER)
            self.state = 49
            self.match(CobolBasicParser.DOT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DataDivisionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DATA(self):
            return self.getToken(CobolBasicParser.DATA, 0)

        def DIVISION(self):
            return self.getToken(CobolBasicParser.DIVISION, 0)

        def DOT(self, i:int=None):
            if i is None:
                return self.getTokens(CobolBasicParser.DOT)
            else:
                return self.getToken(CobolBasicParser.DOT, i)

        def WORKING_STORAGE(self):
            return self.getToken(CobolBasicParser.WORKING_STORAGE, 0)

        def SECTION(self):
            return self.getToken(CobolBasicParser.SECTION, 0)

        def dataItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(CobolBasicParser.DataItemContext)
            else:
                return self.getTypedRuleContext(CobolBasicParser.DataItemContext,i)


        def getRuleIndex(self):
            return CobolBasicParser.RULE_dataDivision

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDataDivision" ):
                listener.enterDataDivision(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDataDivision" ):
                listener.exitDataDivision(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDataDivision" ):
                return visitor.visitDataDivision(self)
            else:
                return visitor.visitChildren(self)




    def dataDivision(self):

        localctx = CobolBasicParser.DataDivisionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_dataDivision)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 51
            self.match(CobolBasicParser.DATA)
            self.state = 52
            self.match(CobolBasicParser.DIVISION)
            self.state = 53
            self.match(CobolBasicParser.DOT)
            self.state = 57
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==5:
                self.state = 54
                self.match(CobolBasicParser.WORKING_STORAGE)
                self.state = 55
                self.match(CobolBasicParser.SECTION)
                self.state = 56
                self.match(CobolBasicParser.DOT)


            self.state = 62
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==40:
                self.state = 59
                self.dataItem()
                self.state = 64
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DataItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LEVEL_NUMBER(self):
            return self.getToken(CobolBasicParser.LEVEL_NUMBER, 0)

        def IDENTIFIER(self):
            return self.getToken(CobolBasicParser.IDENTIFIER, 0)

        def PIC(self):
            return self.getToken(CobolBasicParser.PIC, 0)

        def picClause(self):
            return self.getTypedRuleContext(CobolBasicParser.PicClauseContext,0)


        def DOT(self):
            return self.getToken(CobolBasicParser.DOT, 0)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_dataItem

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDataItem" ):
                listener.enterDataItem(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDataItem" ):
                listener.exitDataItem(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDataItem" ):
                return visitor.visitDataItem(self)
            else:
                return visitor.visitChildren(self)




    def dataItem(self):

        localctx = CobolBasicParser.DataItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_dataItem)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 65
            self.match(CobolBasicParser.LEVEL_NUMBER)
            self.state = 66
            self.match(CobolBasicParser.IDENTIFIER)
            self.state = 67
            self.match(CobolBasicParser.PIC)
            self.state = 68
            self.picClause()
            self.state = 69
            self.match(CobolBasicParser.DOT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PicClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NINE(self):
            return self.getToken(CobolBasicParser.NINE, 0)

        def LPAREN(self):
            return self.getToken(CobolBasicParser.LPAREN, 0)

        def RPAREN(self):
            return self.getToken(CobolBasicParser.RPAREN, 0)

        def INT(self):
            return self.getToken(CobolBasicParser.INT, 0)

        def NUMBER(self):
            return self.getToken(CobolBasicParser.NUMBER, 0)

        def X_CHAR(self):
            return self.getToken(CobolBasicParser.X_CHAR, 0)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_picClause

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPicClause" ):
                listener.enterPicClause(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPicClause" ):
                listener.exitPicClause(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPicClause" ):
                return visitor.visitPicClause(self)
            else:
                return visitor.visitChildren(self)




    def picClause(self):

        localctx = CobolBasicParser.PicClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_picClause)
        self._la = 0 # Token type
        try:
            self.state = 83
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [22]:
                self.enterOuterAlt(localctx, 1)
                self.state = 71
                self.match(CobolBasicParser.NINE)
                self.state = 75
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==37:
                    self.state = 72
                    self.match(CobolBasicParser.LPAREN)
                    self.state = 73
                    _la = self._input.LA(1)
                    if not(_la==41 or _la==42):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 74
                    self.match(CobolBasicParser.RPAREN)


                pass
            elif token in [23]:
                self.enterOuterAlt(localctx, 2)
                self.state = 77
                self.match(CobolBasicParser.X_CHAR)
                self.state = 81
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==37:
                    self.state = 78
                    self.match(CobolBasicParser.LPAREN)
                    self.state = 79
                    _la = self._input.LA(1)
                    if not(_la==41 or _la==42):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 80
                    self.match(CobolBasicParser.RPAREN)


                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ProcedureDivisionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PROCEDURE(self):
            return self.getToken(CobolBasicParser.PROCEDURE, 0)

        def DIVISION(self):
            return self.getToken(CobolBasicParser.DIVISION, 0)

        def DOT(self):
            return self.getToken(CobolBasicParser.DOT, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(CobolBasicParser.StatementContext)
            else:
                return self.getTypedRuleContext(CobolBasicParser.StatementContext,i)


        def getRuleIndex(self):
            return CobolBasicParser.RULE_procedureDivision

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProcedureDivision" ):
                listener.enterProcedureDivision(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProcedureDivision" ):
                listener.exitProcedureDivision(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProcedureDivision" ):
                return visitor.visitProcedureDivision(self)
            else:
                return visitor.visitChildren(self)




    def procedureDivision(self):

        localctx = CobolBasicParser.ProcedureDivisionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_procedureDivision)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 85
            self.match(CobolBasicParser.PROCEDURE)
            self.state = 86
            self.match(CobolBasicParser.DIVISION)
            self.state = 87
            self.match(CobolBasicParser.DOT)
            self.state = 91
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while ((_la) & ~0x3f) == 0 and ((1 << _la) & 585216) != 0:
                self.state = 88
                self.statement()
                self.state = 93
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def displayStmt(self):
            return self.getTypedRuleContext(CobolBasicParser.DisplayStmtContext,0)


        def acceptStmt(self):
            return self.getTypedRuleContext(CobolBasicParser.AcceptStmtContext,0)


        def moveStmt(self):
            return self.getTypedRuleContext(CobolBasicParser.MoveStmtContext,0)


        def addStmt(self):
            return self.getTypedRuleContext(CobolBasicParser.AddStmtContext,0)


        def computeStmt(self):
            return self.getTypedRuleContext(CobolBasicParser.ComputeStmtContext,0)


        def ifStmt(self):
            return self.getTypedRuleContext(CobolBasicParser.IfStmtContext,0)


        def performUntilStmt(self):
            return self.getTypedRuleContext(CobolBasicParser.PerformUntilStmtContext,0)


        def getRuleIndex(self):
            return CobolBasicParser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = CobolBasicParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_statement)
        try:
            self.state = 101
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [9]:
                self.enterOuterAlt(localctx, 1)
                self.state = 94
                self.displayStmt()
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 2)
                self.state = 95
                self.acceptStmt()
                pass
            elif token in [11]:
                self.enterOuterAlt(localctx, 3)
                self.state = 96
                self.moveStmt()
                pass
            elif token in [13]:
                self.enterOuterAlt(localctx, 4)
                self.state = 97
                self.addStmt()
                pass
            elif token in [14]:
                self.enterOuterAlt(localctx, 5)
                self.state = 98
                self.computeStmt()
                pass
            elif token in [15]:
                self.enterOuterAlt(localctx, 6)
                self.state = 99
                self.ifStmt()
                pass
            elif token in [19]:
                self.enterOuterAlt(localctx, 7)
                self.state = 100
                self.performUntilStmt()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DisplayStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DISPLAY(self):
            return self.getToken(CobolBasicParser.DISPLAY, 0)

        def exprList(self):
            return self.getTypedRuleContext(CobolBasicParser.ExprListContext,0)


        def DOT(self):
            return self.getToken(CobolBasicParser.DOT, 0)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_displayStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDisplayStmt" ):
                listener.enterDisplayStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDisplayStmt" ):
                listener.exitDisplayStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDisplayStmt" ):
                return visitor.visitDisplayStmt(self)
            else:
                return visitor.visitChildren(self)




    def displayStmt(self):

        localctx = CobolBasicParser.DisplayStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_displayStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 103
            self.match(CobolBasicParser.DISPLAY)
            self.state = 104
            self.exprList()
            self.state = 105
            self.match(CobolBasicParser.DOT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AcceptStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ACCEPT(self):
            return self.getToken(CobolBasicParser.ACCEPT, 0)

        def IDENTIFIER(self):
            return self.getToken(CobolBasicParser.IDENTIFIER, 0)

        def DOT(self):
            return self.getToken(CobolBasicParser.DOT, 0)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_acceptStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAcceptStmt" ):
                listener.enterAcceptStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAcceptStmt" ):
                listener.exitAcceptStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAcceptStmt" ):
                return visitor.visitAcceptStmt(self)
            else:
                return visitor.visitChildren(self)




    def acceptStmt(self):

        localctx = CobolBasicParser.AcceptStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_acceptStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 107
            self.match(CobolBasicParser.ACCEPT)
            self.state = 108
            self.match(CobolBasicParser.IDENTIFIER)
            self.state = 109
            self.match(CobolBasicParser.DOT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(CobolBasicParser.ExprContext)
            else:
                return self.getTypedRuleContext(CobolBasicParser.ExprContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(CobolBasicParser.COMMA)
            else:
                return self.getToken(CobolBasicParser.COMMA, i)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_exprList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExprList" ):
                listener.enterExprList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExprList" ):
                listener.exitExprList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprList" ):
                return visitor.visitExprList(self)
            else:
                return visitor.visitChildren(self)




    def exprList(self):

        localctx = CobolBasicParser.ExprListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_exprList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 111
            self.expr(0)
            self.state = 118
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while ((_la) & ~0x3f) == 0 and ((1 << _la) & 16149077032960) != 0:
                self.state = 113
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==36:
                    self.state = 112
                    self.match(CobolBasicParser.COMMA)


                self.state = 115
                self.expr(0)
                self.state = 120
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MoveStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MOVE(self):
            return self.getToken(CobolBasicParser.MOVE, 0)

        def expr(self):
            return self.getTypedRuleContext(CobolBasicParser.ExprContext,0)


        def TO(self):
            return self.getToken(CobolBasicParser.TO, 0)

        def IDENTIFIER(self):
            return self.getToken(CobolBasicParser.IDENTIFIER, 0)

        def DOT(self):
            return self.getToken(CobolBasicParser.DOT, 0)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_moveStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMoveStmt" ):
                listener.enterMoveStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMoveStmt" ):
                listener.exitMoveStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMoveStmt" ):
                return visitor.visitMoveStmt(self)
            else:
                return visitor.visitChildren(self)




    def moveStmt(self):

        localctx = CobolBasicParser.MoveStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_moveStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 121
            self.match(CobolBasicParser.MOVE)
            self.state = 122
            self.expr(0)
            self.state = 123
            self.match(CobolBasicParser.TO)
            self.state = 124
            self.match(CobolBasicParser.IDENTIFIER)
            self.state = 125
            self.match(CobolBasicParser.DOT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AddStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ADD(self):
            return self.getToken(CobolBasicParser.ADD, 0)

        def expr(self):
            return self.getTypedRuleContext(CobolBasicParser.ExprContext,0)


        def TO(self):
            return self.getToken(CobolBasicParser.TO, 0)

        def IDENTIFIER(self):
            return self.getToken(CobolBasicParser.IDENTIFIER, 0)

        def DOT(self):
            return self.getToken(CobolBasicParser.DOT, 0)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_addStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAddStmt" ):
                listener.enterAddStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAddStmt" ):
                listener.exitAddStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddStmt" ):
                return visitor.visitAddStmt(self)
            else:
                return visitor.visitChildren(self)




    def addStmt(self):

        localctx = CobolBasicParser.AddStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_addStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 127
            self.match(CobolBasicParser.ADD)
            self.state = 128
            self.expr(0)
            self.state = 129
            self.match(CobolBasicParser.TO)
            self.state = 130
            self.match(CobolBasicParser.IDENTIFIER)
            self.state = 131
            self.match(CobolBasicParser.DOT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComputeStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def COMPUTE(self):
            return self.getToken(CobolBasicParser.COMPUTE, 0)

        def IDENTIFIER(self):
            return self.getToken(CobolBasicParser.IDENTIFIER, 0)

        def ASSIGN(self):
            return self.getToken(CobolBasicParser.ASSIGN, 0)

        def expr(self):
            return self.getTypedRuleContext(CobolBasicParser.ExprContext,0)


        def DOT(self):
            return self.getToken(CobolBasicParser.DOT, 0)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_computeStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComputeStmt" ):
                listener.enterComputeStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComputeStmt" ):
                listener.exitComputeStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComputeStmt" ):
                return visitor.visitComputeStmt(self)
            else:
                return visitor.visitChildren(self)




    def computeStmt(self):

        localctx = CobolBasicParser.ComputeStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_computeStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 133
            self.match(CobolBasicParser.COMPUTE)
            self.state = 134
            self.match(CobolBasicParser.IDENTIFIER)
            self.state = 135
            self.match(CobolBasicParser.ASSIGN)
            self.state = 136
            self.expr(0)
            self.state = 137
            self.match(CobolBasicParser.DOT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(CobolBasicParser.IF, 0)

        def condition(self):
            return self.getTypedRuleContext(CobolBasicParser.ConditionContext,0)


        def END_IF(self):
            return self.getToken(CobolBasicParser.END_IF, 0)

        def DOT(self):
            return self.getToken(CobolBasicParser.DOT, 0)

        def THEN(self):
            return self.getToken(CobolBasicParser.THEN, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(CobolBasicParser.StatementContext)
            else:
                return self.getTypedRuleContext(CobolBasicParser.StatementContext,i)


        def ELSE(self):
            return self.getToken(CobolBasicParser.ELSE, 0)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_ifStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIfStmt" ):
                listener.enterIfStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIfStmt" ):
                listener.exitIfStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfStmt" ):
                return visitor.visitIfStmt(self)
            else:
                return visitor.visitChildren(self)




    def ifStmt(self):

        localctx = CobolBasicParser.IfStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_ifStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 139
            self.match(CobolBasicParser.IF)
            self.state = 140
            self.condition()
            self.state = 142
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==16:
                self.state = 141
                self.match(CobolBasicParser.THEN)


            self.state = 145 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 144
                self.statement()
                self.state = 147 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (((_la) & ~0x3f) == 0 and ((1 << _la) & 585216) != 0):
                    break

            self.state = 155
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==17:
                self.state = 149
                self.match(CobolBasicParser.ELSE)
                self.state = 151 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while True:
                    self.state = 150
                    self.statement()
                    self.state = 153 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if not (((_la) & ~0x3f) == 0 and ((1 << _la) & 585216) != 0):
                        break



            self.state = 157
            self.match(CobolBasicParser.END_IF)
            self.state = 158
            self.match(CobolBasicParser.DOT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PerformUntilStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PERFORM(self):
            return self.getToken(CobolBasicParser.PERFORM, 0)

        def UNTIL(self):
            return self.getToken(CobolBasicParser.UNTIL, 0)

        def condition(self):
            return self.getTypedRuleContext(CobolBasicParser.ConditionContext,0)


        def END_PERFORM(self):
            return self.getToken(CobolBasicParser.END_PERFORM, 0)

        def DOT(self):
            return self.getToken(CobolBasicParser.DOT, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(CobolBasicParser.StatementContext)
            else:
                return self.getTypedRuleContext(CobolBasicParser.StatementContext,i)


        def getRuleIndex(self):
            return CobolBasicParser.RULE_performUntilStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPerformUntilStmt" ):
                listener.enterPerformUntilStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPerformUntilStmt" ):
                listener.exitPerformUntilStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPerformUntilStmt" ):
                return visitor.visitPerformUntilStmt(self)
            else:
                return visitor.visitChildren(self)




    def performUntilStmt(self):

        localctx = CobolBasicParser.PerformUntilStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_performUntilStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 160
            self.match(CobolBasicParser.PERFORM)
            self.state = 161
            self.match(CobolBasicParser.UNTIL)
            self.state = 162
            self.condition()
            self.state = 164 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 163
                self.statement()
                self.state = 166 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (((_la) & ~0x3f) == 0 and ((1 << _la) & 585216) != 0):
                    break

            self.state = 168
            self.match(CobolBasicParser.END_PERFORM)
            self.state = 169
            self.match(CobolBasicParser.DOT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(CobolBasicParser.ExprContext)
            else:
                return self.getTypedRuleContext(CobolBasicParser.ExprContext,i)


        def relOp(self):
            return self.getTypedRuleContext(CobolBasicParser.RelOpContext,0)


        def getRuleIndex(self):
            return CobolBasicParser.RULE_condition

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCondition" ):
                listener.enterCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCondition" ):
                listener.exitCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondition" ):
                return visitor.visitCondition(self)
            else:
                return visitor.visitChildren(self)




    def condition(self):

        localctx = CobolBasicParser.ConditionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_condition)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 171
            self.expr(0)
            self.state = 172
            self.relOp()
            self.state = 173
            self.expr(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RelOpContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def GT(self):
            return self.getToken(CobolBasicParser.GT, 0)

        def LT(self):
            return self.getToken(CobolBasicParser.LT, 0)

        def GE(self):
            return self.getToken(CobolBasicParser.GE, 0)

        def LE(self):
            return self.getToken(CobolBasicParser.LE, 0)

        def ASSIGN(self):
            return self.getToken(CobolBasicParser.ASSIGN, 0)

        def EQ_OP(self):
            return self.getToken(CobolBasicParser.EQ_OP, 0)

        def NE(self):
            return self.getToken(CobolBasicParser.NE, 0)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_relOp

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRelOp" ):
                listener.enterRelOp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRelOp" ):
                listener.exitRelOp(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelOp" ):
                return visitor.visitRelOp(self)
            else:
                return visitor.visitChildren(self)




    def relOp(self):

        localctx = CobolBasicParser.RelOpContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_relOp)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 175
            _la = self._input.LA(1)
            if not(((_la) & ~0x3f) == 0 and ((1 << _la) & 33336328192) != 0):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LPAREN(self):
            return self.getToken(CobolBasicParser.LPAREN, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(CobolBasicParser.ExprContext)
            else:
                return self.getTypedRuleContext(CobolBasicParser.ExprContext,i)


        def RPAREN(self):
            return self.getToken(CobolBasicParser.RPAREN, 0)

        def NUMBER(self):
            return self.getToken(CobolBasicParser.NUMBER, 0)

        def INT(self):
            return self.getToken(CobolBasicParser.INT, 0)

        def STRING(self):
            return self.getToken(CobolBasicParser.STRING, 0)

        def IDENTIFIER(self):
            return self.getToken(CobolBasicParser.IDENTIFIER, 0)

        def MUL(self):
            return self.getToken(CobolBasicParser.MUL, 0)

        def DIV(self):
            return self.getToken(CobolBasicParser.DIV, 0)

        def PLUS(self):
            return self.getToken(CobolBasicParser.PLUS, 0)

        def MINUS(self):
            return self.getToken(CobolBasicParser.MINUS, 0)

        def getRuleIndex(self):
            return CobolBasicParser.RULE_expr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpr" ):
                listener.enterExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpr" ):
                listener.exitExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = CobolBasicParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 34
        self.enterRecursionRule(localctx, 34, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 186
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [37]:
                self.state = 178
                self.match(CobolBasicParser.LPAREN)
                self.state = 179
                self.expr(0)
                self.state = 180
                self.match(CobolBasicParser.RPAREN)
                pass
            elif token in [41]:
                self.state = 182
                self.match(CobolBasicParser.NUMBER)
                pass
            elif token in [42]:
                self.state = 183
                self.match(CobolBasicParser.INT)
                pass
            elif token in [43]:
                self.state = 184
                self.match(CobolBasicParser.STRING)
                pass
            elif token in [39]:
                self.state = 185
                self.match(CobolBasicParser.IDENTIFIER)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 196
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,17,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 194
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,16,self._ctx)
                    if la_ == 1:
                        localctx = CobolBasicParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 188
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 189
                        _la = self._input.LA(1)
                        if not(_la==28 or _la==29):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 190
                        self.expr(7)
                        pass

                    elif la_ == 2:
                        localctx = CobolBasicParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 191
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 192
                        _la = self._input.LA(1)
                        if not(_la==26 or _la==27):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 193
                        self.expr(6)
                        pass

             
                self.state = 198
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,17,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[17] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 6)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 5)
         




