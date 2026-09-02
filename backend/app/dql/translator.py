"""DQL-to-OpenSearch Query DSL Translator — ANTLR4 Visitor.

Walks the parse tree produced by the ANTLR-generated DQLParser and
builds an OpenSearch Query DSL dict (the ``query`` body of a _search
request).
"""

from __future__ import annotations

import sys
import os

# Ensure the generated package is importable
sys.path.insert(0, os.path.dirname(__file__))

from .generated.DQLParser import DQLParser
from .generated.DQLVisitor import DQLVisitor


class DQLTranslator(DQLVisitor):
    """Convert a DQL parse tree into an OpenSearch Query DSL dict."""

    # ── Top-Level ────────────────────────────────────────────────────────────

    def visitQuery(self, ctx: DQLParser.QueryContext):
        """Root rule — return a match_all if the query is empty."""
        or_query = ctx.orQuery()
        if or_query is None:
            return {"match_all": {}}
        return self.visit(or_query)

    # ── Boolean Combinators ──────────────────────────────────────────────────

    def visitOrQuery(self, ctx: DQLParser.OrQueryContext):
        """andQuery (OR andQuery)*  →  bool/should when >1 branch."""
        children = ctx.andQuery()
        if len(children) == 1:
            return self.visit(children[0])
        clauses = [self.visit(c) for c in children]
        return {"bool": {"should": clauses, "minimum_should_match": 1}}

    def visitAndQuery(self, ctx: DQLParser.AndQueryContext):
        """notQuery (AND notQuery)*  →  bool/filter when >1 branch."""
        children = ctx.notQuery()
        if len(children) == 1:
            return self.visit(children[0])
        clauses = [self.visit(c) for c in children]
        return {"bool": {"filter": clauses}}

    def visitNotQuery(self, ctx: DQLParser.NotQueryContext):
        """NOT subQuery  →  bool/must_not."""
        if ctx.NOT():
            inner = self.visit(ctx.subQuery())
            return {"bool": {"must_not": [inner]}}
        return self.visit(ctx.subQuery())

    # ── Sub-Query (grouping / nesting / expressions) ─────────────────────────

    def visitSubQuery(self, ctx: DQLParser.SubQueryContext):
        """Parenthesised group, nested query, or plain expression."""
        if ctx.orQuery():
            return self.visit(ctx.orQuery())
        if ctx.nestedQuery():
            return self.visit(ctx.nestedQuery())
        return self.visit(ctx.expression())

    def visitNestedQuery(self, ctx: DQLParser.NestedQueryContext):
        """field : { orQuery }  →  nested query."""
        field_name = self._field_text(ctx.field())
        inner = self.visit(ctx.orQuery())
        return {"nested": {"path": field_name, "query": inner}}

    # ── Expressions ──────────────────────────────────────────────────────────

    def visitExpression(self, ctx: DQLParser.ExpressionContext):
        """Dispatch to range, field-value, or value expression."""
        if ctx.fieldRangeExpression():
            return self.visit(ctx.fieldRangeExpression())
        if ctx.fieldValueExpression():
            return self.visit(ctx.fieldValueExpression())
        return self.visit(ctx.valueExpression())

    def visitFieldRangeExpression(self, ctx: DQLParser.FieldRangeExpressionContext):
        """field >/>=/</<= value  →  range query."""
        field_name = self._field_text(ctx.field())
        op = self._range_op(ctx.rangeOperator())
        raw_value = self._value_text(ctx.value())
        value = self._coerce_numeric(raw_value)
        return {"range": {field_name: {op: value}}}

    def visitFieldValueExpression(self, ctx: DQLParser.FieldValueExpressionContext):
        """field : listOfValues  →  match/wildcard/bool depending on values."""
        field_name = self._field_text(ctx.field())
        return self._visit_list_with_field(field_name, ctx.listOfValues())

    def visitValueExpression(self, ctx: DQLParser.ValueExpressionContext):
        """Free-text value without a field  →  multi_match."""
        raw = self._value_text(ctx.value())
        if "*" in raw:
            return {"query_string": {"query": raw}}
        return {"multi_match": {"query": raw, "type": "best_fields"}}

    # ── List-of-Values (inside field:value) ──────────────────────────────────

    def _visit_list_with_field(self, field: str, ctx) -> dict:
        """Dispatch into orListOfValues with the field name threaded through."""
        return self._visit_or_values(field, ctx.orListOfValues())

    def _visit_or_values(self, field: str, ctx: DQLParser.OrListOfValuesContext) -> dict:
        children = ctx.andListOfValues()
        if len(children) == 1:
            return self._visit_and_values(field, children[0])
        clauses = [self._visit_and_values(field, c) for c in children]
        return {"bool": {"should": clauses, "minimum_should_match": 1}}

    def _visit_and_values(self, field: str, ctx: DQLParser.AndListOfValuesContext) -> dict:
        children = ctx.notListOfValues()
        if len(children) == 1:
            return self._visit_not_value(field, children[0])
        clauses = [self._visit_not_value(field, c) for c in children]
        return {"bool": {"filter": clauses}}

    def _visit_not_value(self, field: str, ctx: DQLParser.NotListOfValuesContext) -> dict:
        if ctx.NOT():
            inner = self._visit_list_value(field, ctx.listValue())
            return {"bool": {"must_not": [inner]}}
        return self._visit_list_value(field, ctx.listValue())

    def _visit_list_value(self, field: str, ctx: DQLParser.ListValueContext) -> dict:
        if ctx.orListOfValues():
            return self._visit_or_values(field, ctx.orListOfValues())
        return self._make_field_clause(field, ctx.value())

    def _make_field_clause(self, field: str, value_ctx: DQLParser.ValueContext) -> dict:
        """Build the leaf query clause for a single field:value pair."""
        raw = self._value_text(value_ctx)

        # Wildcard query
        if "*" in raw:
            return {"wildcard": {field: {"value": raw, "case_insensitive": True}}}

        # Exact / phrase match
        return {"match_phrase": {field: raw}}

    # ── Value expression (standalone value without field context) ─────────────

    def visitValue(self, ctx: DQLParser.ValueContext):
        """Bare value — returns the raw string."""
        return self._value_text(ctx)

    # ── Helpers ──────────────────────────────────────────────────────────────

    @staticmethod
    def _field_text(ctx: DQLParser.FieldContext) -> str:
        """Extract the field name string."""
        return ctx.UNQUOTED_LITERAL().getText()

    @staticmethod
    def _value_text(ctx: DQLParser.ValueContext) -> str:
        """Extract and clean a value string."""
        if ctx.QUOTED_STRING():
            # Remove surrounding quotes and unescape
            raw = ctx.QUOTED_STRING().getText()
            return raw[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        return ctx.UNQUOTED_LITERAL().getText()

    @staticmethod
    def _range_op(ctx: DQLParser.RangeOperatorContext) -> str:
        """Map DQL range operator to OpenSearch DSL range key."""
        text = ctx.getText()
        return {">=": "gte", "<=": "lte", ">": "gt", "<": "lt"}[text]

    @staticmethod
    def _coerce_numeric(value: str):
        """Attempt to coerce a string value to int or float."""
        try:
            return int(value)
        except ValueError:
            pass
        try:
            return float(value)
        except ValueError:
            return value
