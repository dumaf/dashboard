"""DQL Engine — parse, validate, and explain DQL query strings.

Public API
----------
- ``parse_dql(query) -> dict``      — returns OpenSearch Query DSL
- ``validate_dql(query) -> (ok, err)`` — syntax check
- ``explain_dql(query) -> dict``    — AST explanation for debugging
"""

from __future__ import annotations

from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener

from .generated.DQLLexer import DQLLexer
from .generated.DQLParser import DQLParser
from .translator import DQLTranslator


# ── Custom error listener ────────────────────────────────────────────────────

class _DQLErrorCollector(ErrorListener):
    """Collect syntax errors instead of printing to stderr."""

    def __init__(self):
        super().__init__()
        self.errors: list[str] = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append(f"line {line}:{column} — {msg}")


# ── Internal helpers ─────────────────────────────────────────────────────────

def _build_parser(query: str) -> tuple[DQLParser, _DQLErrorCollector]:
    """Create a DQLParser from a raw query string and attach error listener."""
    input_stream = InputStream(query)
    lexer = DQLLexer(input_stream)
    lexer.removeErrorListeners()

    error_collector = _DQLErrorCollector()
    lexer.addErrorListener(error_collector)

    stream = CommonTokenStream(lexer)
    parser = DQLParser(stream)
    parser.removeErrorListeners()
    parser.addErrorListener(error_collector)

    return parser, error_collector


# ── Public API ───────────────────────────────────────────────────────────────

def parse_dql(query: str) -> dict:
    """Parse a DQL query string and return an OpenSearch Query DSL dict.

    Args:
        query: A DQL query string, e.g. ``'source.ip: "192.168.*" AND destination.port: 443'``

    Returns:
        An OpenSearch Query DSL dict suitable for the ``query`` key of a
        ``_search`` request body.

    Raises:
        ValueError: If the query contains syntax errors.
    """
    if not query or not query.strip():
        return {"match_all": {}}

    parser, errors = _build_parser(query)
    tree = parser.query()

    if errors.errors:
        raise ValueError(
            f"DQL syntax error: {'; '.join(errors.errors)}"
        )

    translator = DQLTranslator()
    return translator.visit(tree)


def validate_dql(query: str) -> tuple[bool, str | None]:
    """Validate DQL syntax without executing.

    Returns:
        A tuple ``(is_valid, error_message)``.
        ``error_message`` is ``None`` when the query is valid.
    """
    if not query or not query.strip():
        return True, None

    parser, errors = _build_parser(query)
    parser.query()  # parse without visiting

    if errors.errors:
        return False, "; ".join(errors.errors)
    return True, None


def explain_dql(query: str) -> dict:
    """Parse a DQL query and return both the DSL and a human-readable AST.

    Returns:
        A dict with keys ``query_dsl``, ``is_valid``, ``error``, and
        ``ast_description``.
    """
    if not query or not query.strip():
        return {
            "query_dsl": {"match_all": {}},
            "is_valid": True,
            "error": None,
            "ast_description": "Empty query — matches all documents.",
            "original_query": query or "",
        }

    parser, errors = _build_parser(query)
    tree = parser.query()

    if errors.errors:
        return {
            "query_dsl": None,
            "is_valid": False,
            "error": "; ".join(errors.errors),
            "ast_description": None,
            "original_query": query,
        }

    translator = DQLTranslator()
    dsl = translator.visit(tree)
    description = _describe_dsl(dsl)

    return {
        "query_dsl": dsl,
        "is_valid": True,
        "error": None,
        "ast_description": description,
        "original_query": query,
    }


# ── AST Description Builder ─────────────────────────────────────────────────

def _describe_dsl(dsl: dict, depth: int = 0) -> str:
    """Generate a human-readable description of a Query DSL dict."""
    indent = "  " * depth

    if "match_all" in dsl:
        return f"{indent}Match ALL documents"

    if "match_phrase" in dsl:
        field, value = next(iter(dsl["match_phrase"].items()))
        return f"{indent}Field '{field}' equals \"{value}\""

    if "wildcard" in dsl:
        field, spec = next(iter(dsl["wildcard"].items()))
        val = spec.get("value", spec) if isinstance(spec, dict) else spec
        return f"{indent}Field '{field}' matches wildcard pattern \"{val}\""

    if "range" in dsl:
        field, spec = next(iter(dsl["range"].items()))
        op, val = next(iter(spec.items()))
        op_map = {"gt": ">", "gte": ">=", "lt": "<", "lte": "<="}
        return f"{indent}Field '{field}' {op_map.get(op, op)} {val}"

    if "multi_match" in dsl:
        q = dsl["multi_match"]["query"]
        return f"{indent}Full-text search for \"{q}\" across all fields"

    if "query_string" in dsl:
        q = dsl["query_string"]["query"]
        return f"{indent}Query string: \"{q}\""

    if "nested" in dsl:
        path = dsl["nested"]["path"]
        inner = _describe_dsl(dsl["nested"]["query"], depth + 1)
        return f"{indent}Nested query on path '{path}':\n{inner}"

    if "bool" in dsl:
        parts = []
        bool_body = dsl["bool"]

        if "filter" in bool_body:
            sub = [_describe_dsl(c, depth + 1) for c in bool_body["filter"]]
            parts.append(f"{indent}AND (all must match):\n" + "\n".join(sub))

        if "should" in bool_body:
            sub = [_describe_dsl(c, depth + 1) for c in bool_body["should"]]
            parts.append(f"{indent}OR (any can match):\n" + "\n".join(sub))

        if "must_not" in bool_body:
            sub = [_describe_dsl(c, depth + 1) for c in bool_body["must_not"]]
            parts.append(f"{indent}NOT (must not match):\n" + "\n".join(sub))

        return "\n".join(parts)

    return f"{indent}[Unknown clause: {list(dsl.keys())}]"
