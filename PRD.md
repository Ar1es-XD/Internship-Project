# PRD: Beginner-Friendly C++ Subset Compiler

**Author:** Chinmaya S (`@Ar1es-XD`)  
**Date:** December 2026  
**Target MVP Deadline:** 14 January 2027

---

## 1. Problem & Goal

Long or cryptic compiler diagnostics make beginner C++ mistakes disproportionately hard to debug. The inspiration comes from competitive programming, where C++ compiler errors are notoriously noisy. Rather than tackling templates and the STL in an initial release, this MVP focuses on a clean C++ subset and nails **clear, pinpointed, beginner-friendly diagnostics**.

**Goal:** Deliver a working compiler for a small C++ subset by **14 January 2027** that translates valid programs into low-level C (built with GCC) and explains errors in plain English.

---

## 2. Target Users

- **Primary:** The author—building deep understanding of lexing, parsing, semantic checking, and code generation from first principles.
- **Secondary:** Beginner C++ learners (peers/classmates) who can compare its error messages directly against GCC.

---

## 3. Scope

The compiler reads a single `.cpp` source file and translates it into low-level C, which GCC compiles into a native executable. Every valid program in this subset must also compile under GCC and produce identical output.

| Area | In MVP | Out of MVP |
| --- | --- | --- |
| Program shape | `int main() { ... }`, optional `return 0;` | Other functions |
| Data | `int` variables declared with an initial value inside `main` | Other types, arrays, pointers, classes |
| Expressions | `+ - * / %`, parentheses | Unary minus, `++`, `+=`, `&&`, `\|\|` |
| Control flow | `if` / `else` and `while` with braces; `== != < <= > >=` | `for`, `else if`, `break`, `continue` |
| Output | `cout << value;`, optional `<< endl` | `cin`, string output |
| Boilerplate | `//` comments; `#include <iostream>` and `using namespace std;` accepted & skipped | STL, templates, optimization |

---

## 4. Requirements

| Requirement | Priority |
| --- | --- |
| Translate every valid program in the subset with output matching GCC | Must |
| Explain 4 core errors: undeclared variable, duplicate declaration, missing semicolon, unmatched brace/bracket | Must |
| Produce no output binary when any error is present | Must |
| Report unsupported C++ features as `"not supported yet"` without crashing | Should |
| Run the full test suite of example programs via one command | Should |
| Inspect intermediate compiler stages (tokens, AST, generated C) | Later |

---

## 5. Error Message Specification

The compiler stops at the first error and prints the file, line, code snippet, caret pointer, plain explanation, and concrete fix:

```text
main.cpp, line 4: missing semicolon

    int age = 18
                ^
A statement must end with ';'.
Try: int age = 18;
```

---

## 6. Success Measures

- At least **20 test programs** (valid + broken) pass with expected output or diagnostic.
- All four core error types point to the exact offending line and column.
- 2–3 classmates compare diagnostics against GCC and provide feedback.
- Every module is written and explainable from scratch without notes.

---

## 7. Milestones & Risk Mitigation

| Milestone | Target Date |
| --- | --- |
| Implementation language lock (Python / OCaml) | 25 Dec 2026 |
| First program running end-to-end through GCC | 30 Dec 2026 |
| Feature freeze | 5 Jan 2027 |
| Diagnostic comparison vs GCC + peer feedback | 10 Jan 2027 |
| Final polish, demo & submission | 13 Jan 2027 |

| Risk | Mitigation |
| --- | --- |
| Schedule compression during end-sem exams | Cut `while` loops first; protect diagnostic quality and test coverage |
| Generated C looks overly high-level | Lower control flow explicitly to labels + `goto` and three-address style operations |
| Variable name collisions in generated C | Prefix all user variables (e.g., `u_sum`) to isolate them from C keywords and temporaries |
