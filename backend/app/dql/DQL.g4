/**
 * OpenSearch Dashboard Query Language (DQL) — ANTLR4 Grammar
 *
 * Ported from the official OpenSearch Dashboards PEG grammar:
 *   src/plugins/data/common/opensearch_query/kuery/ast/kuery.peg
 *
 * Supports:
 *   - Boolean operators: AND, OR, NOT (case-insensitive)
 *   - Field:value matching with quoted and unquoted values
 *   - Wildcard patterns (*)
 *   - Range operators: >, >=, <, <=
 *   - Grouping with parentheses
 *   - Nested queries: field: { subquery }
 *   - Free-text (valueless) expressions
 */

grammar DQL;

// ── Parser Rules ─────────────────────────────────────────────────────────────

query
    : orQuery EOF
    | EOF
    ;

orQuery
    : andQuery (OR andQuery)*
    ;

andQuery
    : notQuery (AND notQuery)*
    ;

notQuery
    : NOT subQuery
    | subQuery
    ;

subQuery
    : LPAREN orQuery RPAREN
    | nestedQuery
    | expression
    ;

nestedQuery
    : field COLON LBRACE orQuery RBRACE
    ;

expression
    : fieldRangeExpression
    | fieldValueExpression
    | valueExpression
    ;

fieldRangeExpression
    : field rangeOperator value
    ;

fieldValueExpression
    : field COLON listOfValues
    ;

valueExpression
    : value
    ;

field
    : UNQUOTED_LITERAL
    ;

listOfValues
    : orListOfValues
    ;

orListOfValues
    : andListOfValues (OR andListOfValues)*
    ;

andListOfValues
    : notListOfValues (AND notListOfValues)*
    ;

notListOfValues
    : NOT listValue
    | listValue
    ;

listValue
    : LPAREN orListOfValues RPAREN
    | value
    ;

value
    : QUOTED_STRING
    | UNQUOTED_LITERAL
    ;

rangeOperator
    : GTE
    | LTE
    | GT
    | LT
    ;

// ── Lexer Rules ──────────────────────────────────────────────────────────────

// Boolean keywords — case-insensitive (must appear before UNQUOTED_LITERAL)
AND : A N D ;
OR  : O R ;
NOT : N O T ;

// Range operators (must appear before any generic rules)
GTE : '>=' ;
LTE : '<=' ;
GT  : '>'  ;
LT  : '<'  ;

// Structural tokens
COLON  : ':' ;
LPAREN : '(' ;
RPAREN : ')' ;
LBRACE : '{' ;
RBRACE : '}' ;

// Quoted string: supports escaped characters inside double quotes
QUOTED_STRING
    : '"' ( '\\' . | ~["\\] )* '"'
    ;

// Unquoted literal: field names, bare values, dotted paths, wildcards, IPs, CIDRs
// Allowed characters: letters, digits, dot, underscore, hyphen, asterisk, slash, square brackets
UNQUOTED_LITERAL
    : [a-zA-Z0-9_*] [-a-zA-Z0-9_.*/'[\]]*
    ;

// Whitespace — skip (handled implicitly between tokens)
WS : [ \t\r\n]+ -> skip ;

// ── Case-Insensitive Letter Fragments ────────────────────────────────────────
fragment A : [aA] ;
fragment D : [dD] ;
fragment N : [nN] ;
fragment O : [oO] ;
fragment R : [rR] ;
fragment T : [tT] ;
