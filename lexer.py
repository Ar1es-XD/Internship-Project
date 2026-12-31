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


def tokenize(source: str, filename: str = "main.cpp") -> list[Token]:
    """Scan C++ subset source text and return a list of Tokens ending with EOF."""
    tokens: list[Token] = []
    lines = source.splitlines()
    i = 0
    n = len(source)
    line = 1
    col = 1

    def advance() -> str:
        nonlocal i, line, col
        ch = source[i]
        i += 1
        if ch == "\n":
            line += 1
            col = 1
        else:
            col += 1
        return ch

    while i < n:
        ch = source[i]

        # 1. Skip whitespace
        if ch in " \t\r\n":
            advance()
            continue

        # 2. Skip single-line comments: // ...
        if ch == "/" and i + 1 < n and source[i + 1] == "/":
            while i < n and source[i] != "\n":
                advance()
            continue

        # 3. Skip #include <...> boilerplate lines
        if ch == "#" and source[i:].startswith("#include"):
            while i < n and source[i] != "\n":
                advance()
            continue

        # 4. Skip `using namespace std;` boilerplate
        if source[i:].startswith("using namespace std;"):
            for _ in range(len("using namespace std;")):
                advance()
            continue

        start_line, start_col = line, col

        # 5. Integer literals
        if ch.isdigit():
            digits = []
            while i < n and source[i].isdigit():
                digits.append(advance())
            tokens.append(Token("NUMBER", "".join(digits), start_line, start_col))
            continue

        # 6. Identifiers and keywords
        if ch.isalpha() or ch == "_":
            chars = []
            while i < n and (source[i].isalnum() or source[i] == "_"):
                chars.append(advance())
            word = "".join(chars)
            kind = KEYWORDS.get(word, "IDENT")
            tokens.append(Token(kind, word, start_line, start_col))
            continue

        # 7. Two-character operators (must be checked before single-char)
        if i + 1 < n and source[i : i + 2] in TWO_CHAR_TOKENS:
            op = advance() + advance()
            tokens.append(Token(TWO_CHAR_TOKENS[op], op, start_line, start_col))
            continue

        # 8. Single-character operators and punctuation
        if ch in SINGLE_CHAR_TOKENS:
            op = advance()
            tokens.append(Token(SINGLE_CHAR_TOKENS[op], op, start_line, start_col))
            continue

        # 9. Unsupported character -> beginner-friendly diagnostic
        src_line = lines[start_line - 1] if start_line - 1 < len(lines) else ""
        raise LexerError(
            filename=filename,
            line=start_line,
            col=start_col,
            source_line=src_line,
            message=f"unexpected character '{ch}' (not supported yet)",
            hint="Only integer arithmetic, comparisons, variables, if/else, while, and cout are supported in this subset.",
        )

    tokens.append(Token("EOF", "", line, col))
    return tokens


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sample = """#include <iostream>
using namespace std;

int main() {
    int sum = 0; // accumulator
    cout << sum << endl;
    return 0;
}
"""
        for tok in tokenize(sample, "sample.cpp"):
            print(tok)
    else:
        path = sys.argv[1]
        with open(path, "r", encoding="utf-8") as f:
            for tok in tokenize(f.read(), path):
                print(tok)
