Symbol Table (conceptual)

- Global scope:
  - Variables assigned at top-level are recorded here.
  - Function names are recorded with parameter lists and AST bodies.

- Local scope (per function):
  - Parameters
  - Locally assigned variables

Example entries:

- Function `salam`: params [] -> FunctionDef node
- Variable `jeneng` (global or local depending on assignment site)

Implementation note: current `semantic.py` collects global names into `globals` set and functions into `functions` dict. A fuller symbol table would include types and scope chains.
