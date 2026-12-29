# Architecture & Design

## Five-Stage Pipeline

1. **Lexer (`lexer`)**
   - Converts raw `.cpp` source text into a stream of typed tokens (`INT`, `IDENT`, `NUMBER`, `IF`, `ELSE`, `WHILE`, `COUT`, operators, punctuation).
   - Attaches exact `(line, col)` spans to every token for accurate caret diagnostics.
   - Skips `//` single-line comments, `#include <iostream>`, and `using namespace std;`.

2. **Parser (`parser`)**
   - Recursive-descent parser constructing a typed Abstract Syntax Tree (AST).
   - Enforces standard arithmetic precedence (`* / %` tighter than `+ -`) and parenthesized grouping.
   - Detects missing semicolons and unmatched braces/brackets with exact opening-symbol locations.

3. **Semantic Checker (`checker`)**
   - Walks the AST maintaining a symbol table of declared `int` variables.
   - Flags **undeclared variable** usage and **duplicate variable declarations** before code generation.

4. **Code Generator (`codegen`)**
   - Lowers the AST into simple, inspectable C:
     - One arithmetic operation per line using compiler-generated temporaries (`t0`, `t1`, ...).
     - `if`/`else` and `while` lowered explicitly to labels (`L0:`, `L1:`) and `goto`.
     - All user variables prefixed with `u_` (e.g., `u_sum`, `u_i`) so they never collide with C keywords or temporaries.

5. **Driver (`driver`)**
   - Runs stages 1–4; halts immediately on the first diagnostic without emitting a binary.
   - Invokes `gcc` on the generated C file to produce the final executable.

---

## Implementation Language

- Primary implementation: **Python 3** (chosen for rapid iteration alongside end-semester exams while preserving full clarity across all 5 compiler stages).
- Test harness: single-command runner validating >= 20 valid and invalid `.cpp` fixtures against expected stdout or diagnostic output.
