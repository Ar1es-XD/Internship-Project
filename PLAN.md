# MVP Execution Plan

| Date | Task | Done When |
| --- | --- | --- |
| 26 Dec | Freeze C++ subset & write 5 valid + 5 broken sample programs | 10 fixtures with expected output/error |
| 27 Dec | Lexer Part 1: numbers, identifiers, keywords, symbols | Simple program prints token stream |
| 28 Dec | Lexer Part 2: `(line, col)` tracking, skip comments/`#include`/`using` | All 5 valid programs tokenize with exact positions |
| 29 Dec | Parser Part 1: arithmetic expressions with brackets & precedence | `2 + 3 * 4` produces correct AST |
| 30 Dec | First end-to-end pipeline: emit simple C + compile with GCC | Program prints `14` for `2 + 3 * 4` |
| 31 Dec | Variables: declaration, assignment, lookup in parser & codegen | Two-variable program compiles and runs |
| 1 Jan | Buffer / catch-up day | All prior fixtures green |
| 2 Jan | Comparisons & `if`/`else` lowered to labels + `goto` | Both branches match GCC output |
| 3 Jan | `while` loops | Sum `1..10` prints `55` |
| 4 Jan | Semantic checker: undeclared & duplicate variable errors | Broken fixtures rejected on exact line |
| 5 Jan | Feature freeze (cut `while` if behind) | All valid fixtures green |
| 6 Jan | Diagnostic formatter (file, line, snippet, caret, explanation, fix) | Undeclared & duplicate errors use final format |
| 7 Jan | Missing semicolon diagnostic | Caret points to exact missing `;` position |
| 8 Jan | Unmatched brace & bracket diagnostics | Points to unclosed opening symbol |
| 9 Jan | Single-command test runner + expand to 20+ fixtures | One command reports pass/fail across 20+ programs |
| 10 Jan | Compare diagnostics vs GCC & collect feedback from 2–3 peers | Feedback logged & messages refined |
| 11 Jan | Bug fixes & code cleanup | Every function explainable cleanly |
| 12 Jan | Final README with usage, examples & limits | Reproducible from scratch |
| 13 Jan | Demo recording & final submission | Submitted 1 day ahead of 14 Jan cutoff |
