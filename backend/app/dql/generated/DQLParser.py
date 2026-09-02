# Generated from DQL.g4 by ANTLR 4.13.2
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
        4,1,15,129,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,1,0,1,0,1,0,1,0,3,0,41,8,
        0,1,1,1,1,1,1,5,1,46,8,1,10,1,12,1,49,9,1,1,2,1,2,1,2,5,2,54,8,2,
        10,2,12,2,57,9,2,1,3,1,3,1,3,3,3,62,8,3,1,4,1,4,1,4,1,4,1,4,1,4,
        3,4,70,8,4,1,5,1,5,1,5,1,5,1,5,1,5,1,6,1,6,1,6,3,6,81,8,6,1,7,1,
        7,1,7,1,7,1,8,1,8,1,8,1,8,1,9,1,9,1,10,1,10,1,11,1,11,1,12,1,12,
        1,12,5,12,100,8,12,10,12,12,12,103,9,12,1,13,1,13,1,13,5,13,108,
        8,13,10,13,12,13,111,9,13,1,14,1,14,1,14,3,14,116,8,14,1,15,1,15,
        1,15,1,15,1,15,3,15,123,8,15,1,16,1,16,1,17,1,17,1,17,0,0,18,0,2,
        4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,0,2,1,0,13,14,1,0,4,
        7,122,0,40,1,0,0,0,2,42,1,0,0,0,4,50,1,0,0,0,6,61,1,0,0,0,8,69,1,
        0,0,0,10,71,1,0,0,0,12,80,1,0,0,0,14,82,1,0,0,0,16,86,1,0,0,0,18,
        90,1,0,0,0,20,92,1,0,0,0,22,94,1,0,0,0,24,96,1,0,0,0,26,104,1,0,
        0,0,28,115,1,0,0,0,30,122,1,0,0,0,32,124,1,0,0,0,34,126,1,0,0,0,
        36,37,3,2,1,0,37,38,5,0,0,1,38,41,1,0,0,0,39,41,5,0,0,1,40,36,1,
        0,0,0,40,39,1,0,0,0,41,1,1,0,0,0,42,47,3,4,2,0,43,44,5,2,0,0,44,
        46,3,4,2,0,45,43,1,0,0,0,46,49,1,0,0,0,47,45,1,0,0,0,47,48,1,0,0,
        0,48,3,1,0,0,0,49,47,1,0,0,0,50,55,3,6,3,0,51,52,5,1,0,0,52,54,3,
        6,3,0,53,51,1,0,0,0,54,57,1,0,0,0,55,53,1,0,0,0,55,56,1,0,0,0,56,
        5,1,0,0,0,57,55,1,0,0,0,58,59,5,3,0,0,59,62,3,8,4,0,60,62,3,8,4,
        0,61,58,1,0,0,0,61,60,1,0,0,0,62,7,1,0,0,0,63,64,5,9,0,0,64,65,3,
        2,1,0,65,66,5,10,0,0,66,70,1,0,0,0,67,70,3,10,5,0,68,70,3,12,6,0,
        69,63,1,0,0,0,69,67,1,0,0,0,69,68,1,0,0,0,70,9,1,0,0,0,71,72,3,20,
        10,0,72,73,5,8,0,0,73,74,5,11,0,0,74,75,3,2,1,0,75,76,5,12,0,0,76,
        11,1,0,0,0,77,81,3,14,7,0,78,81,3,16,8,0,79,81,3,18,9,0,80,77,1,
        0,0,0,80,78,1,0,0,0,80,79,1,0,0,0,81,13,1,0,0,0,82,83,3,20,10,0,
        83,84,3,34,17,0,84,85,3,32,16,0,85,15,1,0,0,0,86,87,3,20,10,0,87,
        88,5,8,0,0,88,89,3,22,11,0,89,17,1,0,0,0,90,91,3,32,16,0,91,19,1,
        0,0,0,92,93,5,14,0,0,93,21,1,0,0,0,94,95,3,24,12,0,95,23,1,0,0,0,
        96,101,3,26,13,0,97,98,5,2,0,0,98,100,3,26,13,0,99,97,1,0,0,0,100,
        103,1,0,0,0,101,99,1,0,0,0,101,102,1,0,0,0,102,25,1,0,0,0,103,101,
        1,0,0,0,104,109,3,28,14,0,105,106,5,1,0,0,106,108,3,28,14,0,107,
        105,1,0,0,0,108,111,1,0,0,0,109,107,1,0,0,0,109,110,1,0,0,0,110,
        27,1,0,0,0,111,109,1,0,0,0,112,113,5,3,0,0,113,116,3,30,15,0,114,
        116,3,30,15,0,115,112,1,0,0,0,115,114,1,0,0,0,116,29,1,0,0,0,117,
        118,5,9,0,0,118,119,3,24,12,0,119,120,5,10,0,0,120,123,1,0,0,0,121,
        123,3,32,16,0,122,117,1,0,0,0,122,121,1,0,0,0,123,31,1,0,0,0,124,
        125,7,0,0,0,125,33,1,0,0,0,126,127,7,1,0,0,127,35,1,0,0,0,10,40,
        47,55,61,69,80,101,109,115,122
    ]

class DQLParser ( Parser ):

    grammarFileName = "DQL.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'>='", "'<='", "'>'", "'<'", "':'", "'('", "')'", 
                     "'{'", "'}'" ]

    symbolicNames = [ "<INVALID>", "AND", "OR", "NOT", "GTE", "LTE", "GT", 
                      "LT", "COLON", "LPAREN", "RPAREN", "LBRACE", "RBRACE", 
                      "QUOTED_STRING", "UNQUOTED_LITERAL", "WS" ]

    RULE_query = 0
    RULE_orQuery = 1
    RULE_andQuery = 2
    RULE_notQuery = 3
    RULE_subQuery = 4
    RULE_nestedQuery = 5
    RULE_expression = 6
    RULE_fieldRangeExpression = 7
    RULE_fieldValueExpression = 8
    RULE_valueExpression = 9
    RULE_field = 10
    RULE_listOfValues = 11
    RULE_orListOfValues = 12
    RULE_andListOfValues = 13
    RULE_notListOfValues = 14
    RULE_listValue = 15
    RULE_value = 16
    RULE_rangeOperator = 17

    ruleNames =  [ "query", "orQuery", "andQuery", "notQuery", "subQuery", 
                   "nestedQuery", "expression", "fieldRangeExpression", 
                   "fieldValueExpression", "valueExpression", "field", "listOfValues", 
                   "orListOfValues", "andListOfValues", "notListOfValues", 
                   "listValue", "value", "rangeOperator" ]

    EOF = Token.EOF
    AND=1
    OR=2
    NOT=3
    GTE=4
    LTE=5
    GT=6
    LT=7
    COLON=8
    LPAREN=9
    RPAREN=10
    LBRACE=11
    RBRACE=12
    QUOTED_STRING=13
    UNQUOTED_LITERAL=14
    WS=15

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class QueryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def orQuery(self):
            return self.getTypedRuleContext(DQLParser.OrQueryContext,0)


        def EOF(self):
            return self.getToken(DQLParser.EOF, 0)

        def getRuleIndex(self):
            return DQLParser.RULE_query

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitQuery" ):
                return visitor.visitQuery(self)
            else:
                return visitor.visitChildren(self)




    def query(self):

        localctx = DQLParser.QueryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_query)
        try:
            self.state = 40
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3, 9, 13, 14]:
                self.enterOuterAlt(localctx, 1)
                self.state = 36
                self.orQuery()
                self.state = 37
                self.match(DQLParser.EOF)
                pass
            elif token in [-1]:
                self.enterOuterAlt(localctx, 2)
                self.state = 39
                self.match(DQLParser.EOF)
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


    class OrQueryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def andQuery(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DQLParser.AndQueryContext)
            else:
                return self.getTypedRuleContext(DQLParser.AndQueryContext,i)


        def OR(self, i:int=None):
            if i is None:
                return self.getTokens(DQLParser.OR)
            else:
                return self.getToken(DQLParser.OR, i)

        def getRuleIndex(self):
            return DQLParser.RULE_orQuery

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrQuery" ):
                return visitor.visitOrQuery(self)
            else:
                return visitor.visitChildren(self)




    def orQuery(self):

        localctx = DQLParser.OrQueryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_orQuery)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 42
            self.andQuery()
            self.state = 47
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 43
                self.match(DQLParser.OR)
                self.state = 44
                self.andQuery()
                self.state = 49
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AndQueryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def notQuery(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DQLParser.NotQueryContext)
            else:
                return self.getTypedRuleContext(DQLParser.NotQueryContext,i)


        def AND(self, i:int=None):
            if i is None:
                return self.getTokens(DQLParser.AND)
            else:
                return self.getToken(DQLParser.AND, i)

        def getRuleIndex(self):
            return DQLParser.RULE_andQuery

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndQuery" ):
                return visitor.visitAndQuery(self)
            else:
                return visitor.visitChildren(self)




    def andQuery(self):

        localctx = DQLParser.AndQueryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_andQuery)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 50
            self.notQuery()
            self.state = 55
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==1:
                self.state = 51
                self.match(DQLParser.AND)
                self.state = 52
                self.notQuery()
                self.state = 57
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NotQueryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NOT(self):
            return self.getToken(DQLParser.NOT, 0)

        def subQuery(self):
            return self.getTypedRuleContext(DQLParser.SubQueryContext,0)


        def getRuleIndex(self):
            return DQLParser.RULE_notQuery

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNotQuery" ):
                return visitor.visitNotQuery(self)
            else:
                return visitor.visitChildren(self)




    def notQuery(self):

        localctx = DQLParser.NotQueryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_notQuery)
        try:
            self.state = 61
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3]:
                self.enterOuterAlt(localctx, 1)
                self.state = 58
                self.match(DQLParser.NOT)
                self.state = 59
                self.subQuery()
                pass
            elif token in [9, 13, 14]:
                self.enterOuterAlt(localctx, 2)
                self.state = 60
                self.subQuery()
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


    class SubQueryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LPAREN(self):
            return self.getToken(DQLParser.LPAREN, 0)

        def orQuery(self):
            return self.getTypedRuleContext(DQLParser.OrQueryContext,0)


        def RPAREN(self):
            return self.getToken(DQLParser.RPAREN, 0)

        def nestedQuery(self):
            return self.getTypedRuleContext(DQLParser.NestedQueryContext,0)


        def expression(self):
            return self.getTypedRuleContext(DQLParser.ExpressionContext,0)


        def getRuleIndex(self):
            return DQLParser.RULE_subQuery

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSubQuery" ):
                return visitor.visitSubQuery(self)
            else:
                return visitor.visitChildren(self)




    def subQuery(self):

        localctx = DQLParser.SubQueryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_subQuery)
        try:
            self.state = 69
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 63
                self.match(DQLParser.LPAREN)
                self.state = 64
                self.orQuery()
                self.state = 65
                self.match(DQLParser.RPAREN)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 67
                self.nestedQuery()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 68
                self.expression()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NestedQueryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def field(self):
            return self.getTypedRuleContext(DQLParser.FieldContext,0)


        def COLON(self):
            return self.getToken(DQLParser.COLON, 0)

        def LBRACE(self):
            return self.getToken(DQLParser.LBRACE, 0)

        def orQuery(self):
            return self.getTypedRuleContext(DQLParser.OrQueryContext,0)


        def RBRACE(self):
            return self.getToken(DQLParser.RBRACE, 0)

        def getRuleIndex(self):
            return DQLParser.RULE_nestedQuery

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNestedQuery" ):
                return visitor.visitNestedQuery(self)
            else:
                return visitor.visitChildren(self)




    def nestedQuery(self):

        localctx = DQLParser.NestedQueryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_nestedQuery)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 71
            self.field()
            self.state = 72
            self.match(DQLParser.COLON)
            self.state = 73
            self.match(DQLParser.LBRACE)
            self.state = 74
            self.orQuery()
            self.state = 75
            self.match(DQLParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def fieldRangeExpression(self):
            return self.getTypedRuleContext(DQLParser.FieldRangeExpressionContext,0)


        def fieldValueExpression(self):
            return self.getTypedRuleContext(DQLParser.FieldValueExpressionContext,0)


        def valueExpression(self):
            return self.getTypedRuleContext(DQLParser.ValueExpressionContext,0)


        def getRuleIndex(self):
            return DQLParser.RULE_expression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpression" ):
                return visitor.visitExpression(self)
            else:
                return visitor.visitChildren(self)




    def expression(self):

        localctx = DQLParser.ExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_expression)
        try:
            self.state = 80
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 77
                self.fieldRangeExpression()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 78
                self.fieldValueExpression()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 79
                self.valueExpression()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FieldRangeExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def field(self):
            return self.getTypedRuleContext(DQLParser.FieldContext,0)


        def rangeOperator(self):
            return self.getTypedRuleContext(DQLParser.RangeOperatorContext,0)


        def value(self):
            return self.getTypedRuleContext(DQLParser.ValueContext,0)


        def getRuleIndex(self):
            return DQLParser.RULE_fieldRangeExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldRangeExpression" ):
                return visitor.visitFieldRangeExpression(self)
            else:
                return visitor.visitChildren(self)




    def fieldRangeExpression(self):

        localctx = DQLParser.FieldRangeExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_fieldRangeExpression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 82
            self.field()
            self.state = 83
            self.rangeOperator()
            self.state = 84
            self.value()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FieldValueExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def field(self):
            return self.getTypedRuleContext(DQLParser.FieldContext,0)


        def COLON(self):
            return self.getToken(DQLParser.COLON, 0)

        def listOfValues(self):
            return self.getTypedRuleContext(DQLParser.ListOfValuesContext,0)


        def getRuleIndex(self):
            return DQLParser.RULE_fieldValueExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldValueExpression" ):
                return visitor.visitFieldValueExpression(self)
            else:
                return visitor.visitChildren(self)




    def fieldValueExpression(self):

        localctx = DQLParser.FieldValueExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_fieldValueExpression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 86
            self.field()
            self.state = 87
            self.match(DQLParser.COLON)
            self.state = 88
            self.listOfValues()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValueExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def value(self):
            return self.getTypedRuleContext(DQLParser.ValueContext,0)


        def getRuleIndex(self):
            return DQLParser.RULE_valueExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValueExpression" ):
                return visitor.visitValueExpression(self)
            else:
                return visitor.visitChildren(self)




    def valueExpression(self):

        localctx = DQLParser.ValueExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_valueExpression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 90
            self.value()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FieldContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def UNQUOTED_LITERAL(self):
            return self.getToken(DQLParser.UNQUOTED_LITERAL, 0)

        def getRuleIndex(self):
            return DQLParser.RULE_field

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitField" ):
                return visitor.visitField(self)
            else:
                return visitor.visitChildren(self)




    def field(self):

        localctx = DQLParser.FieldContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_field)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 92
            self.match(DQLParser.UNQUOTED_LITERAL)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ListOfValuesContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def orListOfValues(self):
            return self.getTypedRuleContext(DQLParser.OrListOfValuesContext,0)


        def getRuleIndex(self):
            return DQLParser.RULE_listOfValues

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitListOfValues" ):
                return visitor.visitListOfValues(self)
            else:
                return visitor.visitChildren(self)




    def listOfValues(self):

        localctx = DQLParser.ListOfValuesContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_listOfValues)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 94
            self.orListOfValues()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OrListOfValuesContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def andListOfValues(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DQLParser.AndListOfValuesContext)
            else:
                return self.getTypedRuleContext(DQLParser.AndListOfValuesContext,i)


        def OR(self, i:int=None):
            if i is None:
                return self.getTokens(DQLParser.OR)
            else:
                return self.getToken(DQLParser.OR, i)

        def getRuleIndex(self):
            return DQLParser.RULE_orListOfValues

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrListOfValues" ):
                return visitor.visitOrListOfValues(self)
            else:
                return visitor.visitChildren(self)




    def orListOfValues(self):

        localctx = DQLParser.OrListOfValuesContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_orListOfValues)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 96
            self.andListOfValues()
            self.state = 101
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,6,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 97
                    self.match(DQLParser.OR)
                    self.state = 98
                    self.andListOfValues() 
                self.state = 103
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,6,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AndListOfValuesContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def notListOfValues(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DQLParser.NotListOfValuesContext)
            else:
                return self.getTypedRuleContext(DQLParser.NotListOfValuesContext,i)


        def AND(self, i:int=None):
            if i is None:
                return self.getTokens(DQLParser.AND)
            else:
                return self.getToken(DQLParser.AND, i)

        def getRuleIndex(self):
            return DQLParser.RULE_andListOfValues

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndListOfValues" ):
                return visitor.visitAndListOfValues(self)
            else:
                return visitor.visitChildren(self)




    def andListOfValues(self):

        localctx = DQLParser.AndListOfValuesContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_andListOfValues)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 104
            self.notListOfValues()
            self.state = 109
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,7,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 105
                    self.match(DQLParser.AND)
                    self.state = 106
                    self.notListOfValues() 
                self.state = 111
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,7,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NotListOfValuesContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NOT(self):
            return self.getToken(DQLParser.NOT, 0)

        def listValue(self):
            return self.getTypedRuleContext(DQLParser.ListValueContext,0)


        def getRuleIndex(self):
            return DQLParser.RULE_notListOfValues

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNotListOfValues" ):
                return visitor.visitNotListOfValues(self)
            else:
                return visitor.visitChildren(self)




    def notListOfValues(self):

        localctx = DQLParser.NotListOfValuesContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_notListOfValues)
        try:
            self.state = 115
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3]:
                self.enterOuterAlt(localctx, 1)
                self.state = 112
                self.match(DQLParser.NOT)
                self.state = 113
                self.listValue()
                pass
            elif token in [9, 13, 14]:
                self.enterOuterAlt(localctx, 2)
                self.state = 114
                self.listValue()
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


    class ListValueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LPAREN(self):
            return self.getToken(DQLParser.LPAREN, 0)

        def orListOfValues(self):
            return self.getTypedRuleContext(DQLParser.OrListOfValuesContext,0)


        def RPAREN(self):
            return self.getToken(DQLParser.RPAREN, 0)

        def value(self):
            return self.getTypedRuleContext(DQLParser.ValueContext,0)


        def getRuleIndex(self):
            return DQLParser.RULE_listValue

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitListValue" ):
                return visitor.visitListValue(self)
            else:
                return visitor.visitChildren(self)




    def listValue(self):

        localctx = DQLParser.ListValueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_listValue)
        try:
            self.state = 122
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [9]:
                self.enterOuterAlt(localctx, 1)
                self.state = 117
                self.match(DQLParser.LPAREN)
                self.state = 118
                self.orListOfValues()
                self.state = 119
                self.match(DQLParser.RPAREN)
                pass
            elif token in [13, 14]:
                self.enterOuterAlt(localctx, 2)
                self.state = 121
                self.value()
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


    class ValueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def QUOTED_STRING(self):
            return self.getToken(DQLParser.QUOTED_STRING, 0)

        def UNQUOTED_LITERAL(self):
            return self.getToken(DQLParser.UNQUOTED_LITERAL, 0)

        def getRuleIndex(self):
            return DQLParser.RULE_value

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValue" ):
                return visitor.visitValue(self)
            else:
                return visitor.visitChildren(self)




    def value(self):

        localctx = DQLParser.ValueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_value)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 124
            _la = self._input.LA(1)
            if not(_la==13 or _la==14):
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


    class RangeOperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def GTE(self):
            return self.getToken(DQLParser.GTE, 0)

        def LTE(self):
            return self.getToken(DQLParser.LTE, 0)

        def GT(self):
            return self.getToken(DQLParser.GT, 0)

        def LT(self):
            return self.getToken(DQLParser.LT, 0)

        def getRuleIndex(self):
            return DQLParser.RULE_rangeOperator

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRangeOperator" ):
                return visitor.visitRangeOperator(self)
            else:
                return visitor.visitChildren(self)




    def rangeOperator(self):

        localctx = DQLParser.RangeOperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_rangeOperator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 126
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 240) != 0)):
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





