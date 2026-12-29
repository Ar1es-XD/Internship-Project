"""Stage 1: Lexer for the C++ subset compiler.

Converts raw .cpp source code into a stream of typed tokens with exact
1-indexed (line, col) positions for beginner-friendly caret diagnostics.
"""

from dataclasses import dataclass
import sys


KEYWORDS = {
    "int": "INT",
    "main": "MAIN",
    "return": "RETURN",
    "if": "IF",
    "else": "ELSE",
    "while": "WHILE",
    "cout": "COUT",
    "endl": "ENDL",
}

TWO_CHAR_TOKENS = {
    "<<": "SHL",
    "==": "EQ",
    "!=": "NEQ",
    "<=": "LTE",
    ">=": "GTE",
}

SINGLE_CHAR_TOKENS = {
    "+": "PLUS",
    "-": "MINUS",
    "*": "STAR",
    "/": "SLASH",
    "%": "PERCENT",
    "=": "ASSIGN",
    "<": "LT",
    ">": "GT",
    "(": "LPAREN",
    ")": "RPAREN",
    "{": "LBRACE",
    "}": "RBRACE",
    ";": "SEMICOLON",
}


@dataclass(frozen=True)
class Token:
    kind: str
    value: str
    line: int
    col: int


class LexerError(Exception):
    def __init__(self, filename: str, line: int, col: int, source_line: str, message: str, hint: str):
        self.filename = filename
        self.line = line
        self.col = col
        self.source_line = source_line
        self.message = message
        self.hint = hint
        super().__init__(self.format())

    def format(self) -> str:
        caret = " " * (self.col - 1) + "^"
        return (
            f"{self.filename}, line {self.line}: {self.message}\n\n"
            f"    {self.source_line}\n"
            f"    {caret}\n"
            f"{self.hint}"
        )
