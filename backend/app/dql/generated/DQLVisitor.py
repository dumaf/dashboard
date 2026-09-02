# Generated from DQL.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .DQLParser import DQLParser
else:
    from DQLParser import DQLParser

# This class defines a complete generic visitor for a parse tree produced by DQLParser.

class DQLVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by DQLParser#query.
    def visitQuery(self, ctx:DQLParser.QueryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#orQuery.
    def visitOrQuery(self, ctx:DQLParser.OrQueryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#andQuery.
    def visitAndQuery(self, ctx:DQLParser.AndQueryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#notQuery.
    def visitNotQuery(self, ctx:DQLParser.NotQueryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#subQuery.
    def visitSubQuery(self, ctx:DQLParser.SubQueryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#nestedQuery.
    def visitNestedQuery(self, ctx:DQLParser.NestedQueryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#expression.
    def visitExpression(self, ctx:DQLParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#fieldRangeExpression.
    def visitFieldRangeExpression(self, ctx:DQLParser.FieldRangeExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#fieldValueExpression.
    def visitFieldValueExpression(self, ctx:DQLParser.FieldValueExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#valueExpression.
    def visitValueExpression(self, ctx:DQLParser.ValueExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#field.
    def visitField(self, ctx:DQLParser.FieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#listOfValues.
    def visitListOfValues(self, ctx:DQLParser.ListOfValuesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#orListOfValues.
    def visitOrListOfValues(self, ctx:DQLParser.OrListOfValuesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#andListOfValues.
    def visitAndListOfValues(self, ctx:DQLParser.AndListOfValuesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#notListOfValues.
    def visitNotListOfValues(self, ctx:DQLParser.NotListOfValuesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#listValue.
    def visitListValue(self, ctx:DQLParser.ListValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#value.
    def visitValue(self, ctx:DQLParser.ValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DQLParser#rangeOperator.
    def visitRangeOperator(self, ctx:DQLParser.RangeOperatorContext):
        return self.visitChildren(ctx)



del DQLParser