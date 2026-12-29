# C++ Subset Compiler (Beginner-Friendly Diagnostics)

A compiler that translates a focused subset of C++ into low-level C (compiled via GCC), built with one primary goal: **plain-English, actionable compiler diagnostics** that tell beginners *where* a mistake is, *why* it happened, and *how* to fix it.

> **Status:** Specification & architecture complete · Implementation in progress (Target MVP: **14 January 2027**)

---

## Why This Project Exists

Standard C++ compilers emit dense, intimidating errors even for simple mistakes. While competitive programmers feel this most acutely with templates and STL errors, beginners hit the same wall on missing semicolons, unmatched braces, and undeclared variables.

This project builds a clean, end-to-end five-stage compiler pipeline from scratch so every stage is inspectable, testable, and explainable without a black box.

---

## Compiler Pipeline

```text
Source (.cpp)
   │
   ▼
1. Lexer        → Tokens with exact (line, column) spans; skips // comments, #include, using
   │
   ▼
2. Parser       → Abstract Syntax Tree (AST) with proper operator precedence
   │
   ▼
3. Checker      → Symbol table validation (undeclared / duplicate variables)
   │
   ▼
4. Codegen      → Low-level C (one operation per line; labels & goto for control flow)
   │
   ▼
5. Driver (GCC) → Native executable matching GCC's exact runtime output
```

---

## Supported C++ Subset (MVP)

| Area | Included in MVP | Out of Scope (MVP) |
| --- | --- | --- |
| **Program shape** | `int main() { ... }`, optional `return 0;` | Additional functions |
| **Variables** | `int` variables initialized at declaration inside `main` | Other types, arrays, pointers, classes |
| **Expressions** | `+`, `-`, `*`, `/`, `%`, parentheses | Unary minus, `++`, `+=`, `&&`, `\|\|` |
| **Control flow** | `if` / `else`, `while` (braced), `== != < <= > >=` | `for`, `else if`, `break`, `continue` |
| **Output** | `cout << value;` and `cout << value << endl;` | `cin`, string/text output |
| **Boilerplate** | `//` comments, `#include <iostream>`, `using namespace std;` | STL, templates, optimization passes |

### Example Supported Program

```cpp
#include <iostream>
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
```

---

## Diagnostic Format

Every error halts compilation before codegen (producing no broken binary) and prints:
1. File name and line number
2. Source line with caret pointer (`^`)
3. Plain-English explanation
4. Concrete suggested fix

```text
main.cpp, line 4: missing semicolon

    int age = 18
                ^
A statement must end with ';'.
Try: int age = 18;
```

**Core Diagnostics (MVP):**
- Undeclared variable
- Duplicate variable declaration
- Missing semicolon
- Unmatched brace or bracket
- Graceful `"not supported yet"` message for out-of-subset C++ syntax (no crashes)

---

## Documentation

- **[PRD.md](./PRD.md)** — Full Product Requirements Document (goals, scope, success metrics, risks)
- **[ARCHITECTURE.md](./ARCHITECTURE.md)** — Compiler stage design, variable-prefixing rules, and implementation notes
- **[PLAN.md](./PLAN.md)** — Day-by-day MVP execution schedule through 13 January 2027
