"""Comprehensive test suite for the DQL (Dashboard Query Language) ANTLR engine.

Tests cover:
  - Simple field:value queries
  - Boolean operators (AND, OR, NOT)
  - Grouped expressions with parentheses
  - Range expressions (>, >=, <, <=)
  - Wildcard queries
  - Nested queries
  - Value-list queries (field: (val1 OR val2))
  - Free-text (valueless) expressions
  - Empty queries
  - Invalid syntax detection
  - Explain and AST description
"""

import sys
import os
import unittest

# Add the backend directory to sys.path so we can import app.dql
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.dql import parse_dql, validate_dql, explain_dql


class TestSimpleFieldValue(unittest.TestCase):
    """Test simple field:value expressions."""

    def test_unquoted_value(self):
        result = parse_dql("status: 200")
        self.assertEqual(result, {"match_phrase": {"status": "200"}})

    def test_quoted_value(self):
        result = parse_dql('source.ip: "192.168.1.10"')
        self.assertEqual(result, {"match_phrase": {"source.ip": "192.168.1.10"}})

    def test_dotted_field(self):
        result = parse_dql("event.dataset: suricata")
        self.assertEqual(result, {"match_phrase": {"event.dataset": "suricata"}})


class TestWildcard(unittest.TestCase):
    """Test wildcard pattern matching."""

    def test_trailing_wildcard(self):
        result = parse_dql("source.ip: 192.168.*")
        self.assertIn("wildcard", result)
        self.assertEqual(result["wildcard"]["source.ip"]["value"], "192.168.*")

    def test_leading_wildcard(self):
        result = parse_dql("host: *.example.com")
        self.assertIn("wildcard", result)
        self.assertEqual(result["wildcard"]["host"]["value"], "*.example.com")

    def test_quoted_wildcard(self):
        result = parse_dql('source.ip: "192.168.*"')
        self.assertIn("wildcard", result)
        self.assertEqual(result["wildcard"]["source.ip"]["value"], "192.168.*")


class TestBooleanOperators(unittest.TestCase):
    """Test AND, OR, NOT operators."""

    def test_and(self):
        result = parse_dql("source.ip: 10.0.0.1 AND destination.port: 443")
        self.assertIn("bool", result)
        self.assertIn("filter", result["bool"])
        self.assertEqual(len(result["bool"]["filter"]), 2)

    def test_or(self):
        result = parse_dql("status: 200 OR status: 404")
        self.assertIn("bool", result)
        self.assertIn("should", result["bool"])
        self.assertEqual(len(result["bool"]["should"]), 2)
        self.assertEqual(result["bool"]["minimum_should_match"], 1)

    def test_not(self):
        result = parse_dql("NOT status: 500")
        self.assertIn("bool", result)
        self.assertIn("must_not", result["bool"])
        self.assertEqual(len(result["bool"]["must_not"]), 1)

    def test_case_insensitive_operators(self):
        # AND is case-insensitive in the lexer
        result1 = parse_dql("a: 1 AND b: 2")
        result2 = parse_dql("a: 1 and b: 2")
        self.assertIn("bool", result1)
        self.assertIn("bool", result2)

    def test_triple_and(self):
        result = parse_dql("a: 1 AND b: 2 AND c: 3")
        self.assertIn("bool", result)
        self.assertEqual(len(result["bool"]["filter"]), 3)


class TestGrouping(unittest.TestCase):
    """Test parenthesised grouping."""

    def test_simple_group(self):
        result = parse_dql("(status: 200 OR status: 404) AND protocol: tcp")
        self.assertIn("bool", result)
        self.assertIn("filter", result["bool"])
        # First filter element should be a bool/should (the OR group)
        or_clause = result["bool"]["filter"][0]
        self.assertIn("bool", or_clause)
        self.assertIn("should", or_clause["bool"])

    def test_value_list_grouping(self):
        result = parse_dql("status: (200 OR 404)")
        self.assertIn("bool", result)
        self.assertIn("should", result["bool"])


class TestRangeExpressions(unittest.TestCase):
    """Test range operators: >, >=, <, <=."""

    def test_gt(self):
        result = parse_dql("bytes > 1000")
        self.assertEqual(result, {"range": {"bytes": {"gt": 1000}}})

    def test_gte(self):
        result = parse_dql("bytes >= 500")
        self.assertEqual(result, {"range": {"bytes": {"gte": 500}}})

    def test_lt(self):
        result = parse_dql("bytes < 100")
        self.assertEqual(result, {"range": {"bytes": {"lt": 100}}})

    def test_lte(self):
        result = parse_dql("bytes <= 50")
        self.assertEqual(result, {"range": {"bytes": {"lte": 50}}})

    def test_range_with_string_value(self):
        result = parse_dql('timestamp >= "2024-01-01"')
        self.assertIn("range", result)
        self.assertEqual(result["range"]["timestamp"]["gte"], "2024-01-01")

    def test_range_with_float(self):
        result = parse_dql("score > 3.5")
        self.assertEqual(result, {"range": {"score": {"gt": 3.5}}})


class TestNestedQueries(unittest.TestCase):
    """Test nested query syntax: field: { subquery }."""

    def test_simple_nested(self):
        result = parse_dql('tags: { name: "critical" }')
        self.assertIn("nested", result)
        self.assertEqual(result["nested"]["path"], "tags")
        self.assertEqual(
            result["nested"]["query"],
            {"match_phrase": {"name": "critical"}}
        )

    def test_nested_with_boolean(self):
        result = parse_dql("tags: { name: critical AND priority > 3 }")
        self.assertIn("nested", result)
        inner = result["nested"]["query"]
        self.assertIn("bool", inner)
        self.assertIn("filter", inner["bool"])


class TestFreeText(unittest.TestCase):
    """Test free-text (valueless) expressions."""

    def test_simple_text(self):
        result = parse_dql("hello")
        self.assertEqual(result, {"multi_match": {"query": "hello", "type": "best_fields"}})

    def test_wildcard_free_text(self):
        result = parse_dql("error*")
        self.assertIn("query_string", result)


class TestEmptyQuery(unittest.TestCase):
    """Test empty and whitespace-only queries."""

    def test_empty_string(self):
        result = parse_dql("")
        self.assertEqual(result, {"match_all": {}})

    def test_whitespace_only(self):
        result = parse_dql("   ")
        self.assertEqual(result, {"match_all": {}})

    def test_none(self):
        result = parse_dql(None)
        self.assertEqual(result, {"match_all": {}})


class TestValidation(unittest.TestCase):
    """Test DQL syntax validation."""

    def test_valid_query(self):
        ok, err = validate_dql("source.ip: 10.0.0.1 AND destination.port: 443")
        self.assertTrue(ok)
        self.assertIsNone(err)

    def test_invalid_starts_with_and(self):
        ok, err = validate_dql("AND AND")
        self.assertFalse(ok)
        self.assertIsNotNone(err)

    def test_empty_is_valid(self):
        ok, err = validate_dql("")
        self.assertTrue(ok)
        self.assertIsNone(err)

    def test_valid_complex(self):
        ok, err = validate_dql(
            '(source.ip: "192.168.*" OR source.ip: "10.0.*") AND destination.port: 443'
        )
        self.assertTrue(ok)
        self.assertIsNone(err)


class TestExplain(unittest.TestCase):
    """Test DQL explain/AST description."""

    def test_explain_valid(self):
        result = explain_dql("source.ip: 192.168.* AND destination.port: 443")
        self.assertTrue(result["is_valid"])
        self.assertIsNotNone(result["query_dsl"])
        self.assertIsNotNone(result["ast_description"])
        self.assertIsNone(result["error"])

    def test_explain_invalid(self):
        result = explain_dql("AND OR NOT")
        self.assertFalse(result["is_valid"])
        self.assertIsNotNone(result["error"])

    def test_explain_empty(self):
        result = explain_dql("")
        self.assertTrue(result["is_valid"])
        self.assertEqual(result["query_dsl"], {"match_all": {}})


class TestComplexQueries(unittest.TestCase):
    """Test complex real-world DQL queries."""

    def test_soc_alert_query(self):
        query = (
            'event.dataset: "suricata" AND NOT suricata.signature: "ET INFO" '
            'AND destination.port: (443 OR 80)'
        )
        result = parse_dql(query)
        self.assertIn("bool", result)

    def test_network_analysis(self):
        query = '(source.ip: 192.168.* OR source.ip: 10.0.*) AND destination.port > 8000'
        result = parse_dql(query)
        self.assertIn("bool", result)
        filters = result["bool"]["filter"]
        self.assertEqual(len(filters), 2)
        # First clause is an OR group, second is a range
        self.assertIn("bool", filters[0])
        self.assertIn("range", filters[1])

    def test_multi_field_and_or(self):
        query = (
            'source.ip: "10.0.0.1" AND '
            '(destination.port: 443 OR destination.port: 80) AND '
            'network.transport: tcp'
        )
        result = parse_dql(query)
        self.assertIn("bool", result)
        self.assertEqual(len(result["bool"]["filter"]), 3)


if __name__ == "__main__":
    unittest.main()
