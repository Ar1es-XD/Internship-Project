"""Self-checks for Stage 1 Lexer (lexer.py)."""

from lexer import LexerError, Token, tokenize


def test_arithmetic_and_positions():
    src = "int x = 2 + 3 * 4;\n"
    toks = tokenize(src)
    assert [(t.kind, t.value, t.line, t.col) for t in toks] == [
        ("INT", "int", 1, 1),
        ("IDENT", "x", 1, 5),
        ("ASSIGN", "=", 1, 7),
        ("NUMBER", "2", 1, 9),
        ("PLUS", "+", 1, 11),
        ("NUMBER", "3", 1, 13),
        ("STAR", "*", 1, 15),
        ("NUMBER", "4", 1, 17),
        ("SEMICOLON", ";", 1, 18),
        ("EOF", "", 2, 1),
    ]


def test_full_subset_program_with_boilerplate_and_comments():
    src = """#include <iostream>
using namespace std;

int main() {
    int i = 1;
    int sum = 0;
    while (i <= 10) {
        sum = sum + i;
        i = i + 1;
    }
    cout << sum << endl; // 55
    return 0;
}
"""
    toks = tokenize(src, "sum.cpp")
    kinds = [t.kind for t in toks]
    assert kinds[:7] == ["INT", "MAIN", "LPAREN", "RPAREN", "LBRACE", "INT", "IDENT"]
    assert "LTE" in kinds
    assert "SHL" in kinds
    assert "ENDL" in kinds
    assert kinds[-1] == "EOF"
    # Verify exact line/col of `while` (line 7, col 5)
    while_tok = next(t for t in toks if t.kind == "WHILE")
    assert (while_tok.line, while_tok.col) == (7, 5)


def test_two_char_operators():
    src = "== != <= >= << < > ="
    toks = tokenize(src)
    assert [t.kind for t in toks[:-1]] == ["EQ", "NEQ", "LTE", "GTE", "SHL", "LT", "GT", "ASSIGN"]


def test_unsupported_character_diagnostic():
    src = "int main() {\n    int x = @;\n}\n"
    try:
        tokenize(src, "broken.cpp")
        assert False, "Expected LexerError"
    except LexerError as err:
        msg = str(err)
        assert "broken.cpp, line 2:" in msg
        assert "int x = @;" in msg
        assert "^" in msg
        assert err.line == 2 and err.col == 13


if __name__ == "__main__":
    test_arithmetic_and_positions()
    test_full_subset_program_with_boilerplate_and_comments()
    test_two_char_operators()
    test_unsupported_character_diagnostic()
    print("All 4 lexer checks passed.")
