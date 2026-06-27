# TESTING GUIDE - Step by Step

## SETUP (Awal)

```powershell
cd c:\xampp\htdocs\UAS\mini_compiler
```

---

## STEP 1: VERIFY LEXER (Tokenizer)

**Tujuan**: Test bahwa lexer bisa tokenize source code Jawa dengan benar

### 1.1 Test Keyword Recognition
```powershell
python -c "
from mini_compiler.lexer import KEYWORDS, BUILTINS
print('Keywords:', len(KEYWORDS), 'total')
print(KEYWORDS)
print()
print('Built-ins:', len(BUILTINS), 'total')
print(BUILTINS)
"
```

**Expected Output**:
```
Keywords: 13 total
{'yen': 'IF', 'liyane': 'ELSE', 'nalika': 'WHILE', ...}

Built-ins: 6 total
{'tampil': 'print', 'panjenengan_len': 'len', ...}
```

### 1.2 Test Tokenization (sample.myj)
```powershell
python -c "
from mini_compiler.lexer import lex
src = open('sample.myj').read()
tokens = lex(src)
for i, t in enumerate(tokens[:15]):
    print(f'{i}: {t.type:15} = {repr(t.value)[:20]:20} (line {t.line})')
"
```

**Expected Output**:
```
0: DEF             = 'gawe'              (line 1)
1: ID              = 'salam'             (line 1)
2: LPAREN          = '('                 (line 1)
3: RPAREN          = ')'                 (line 1)
4: COLON           = ':'                 (line 1)
5: NEWLINE         = '\n'                (line 1)
6: INDENT          = 4                   (line 2)
7: ID              = 'tampil'            (line 2)
...
```

### 1.3 Check Indentation Handling
```powershell
python -c "
from mini_compiler.lexer import lex
src = '''gawe test():
    x = 1
    y = 2

gawe main():
    z = 3
'''
tokens = lex(src)
indent_dedent = [t for t in tokens if t.type in ('INDENT', 'DEDENT')]
print('INDENT/DEDENT tokens found:')
for t in indent_dedent:
    print(f'  {t.type} at line {t.line}')
"
```

**Expected Output**:
```
INDENT/DEDENT tokens found:
  INDENT at line 2
  DEDENT at line 4
  INDENT at line 5
  DEDENT at line 6
```

---

## STEP 2: VERIFY PARSER (Build AST)

**Tujuan**: Test bahwa parser bisa build Abstract Syntax Tree

### 2.1 Parse Simple Program
```powershell
python -c "
from mini_compiler.parser import parse_text

src = '''gawe hello():
    tampil(\"Hi\")

hello()
'''

ast = parse_text(src)
print('AST Root:', type(ast).__name__)
print('Statements:', len(ast.statements))
for i, stmt in enumerate(ast.statements):
    print(f'  {i}: {type(stmt).__name__}')
"
```

**Expected Output**:
```
AST Root: Program
Statements: 2
  0: FunctionDef
  1: ExprStmt
```

### 2.2 Parse with Conditions (If-Else)
```powershell
python -c "
from mini_compiler.parser import parse_text

src = '''yen x > 5:
    tampil(\"big\")
liyane:
    tampil(\"small\")
'''

ast = parse_text(src)
stmt = ast.statements[0]
print('Statement type:', type(stmt).__name__)
print('Has condition:', hasattr(stmt, 'cond'))
print('Has then_body:', hasattr(stmt, 'then_body'))
print('Has else_body:', hasattr(stmt, 'else_body'))
print('Then body statements:', len(stmt.then_body))
print('Else body statements:', len(stmt.else_body))
"
```

**Expected Output**:
```
Statement type: If
Has condition: True
Has then_body: True
Has else_body: True
Then body statements: 1
Else body statements: 1
```

### 2.3 Parse Function Call with Arguments
```powershell
python -c "
from mini_compiler.parser import parse_text
from mini_compiler.ast_nodes import Call, Name

src = 'tampil(panjenengan_len(\"test\"))'
ast = parse_text(src)
stmt = ast.statements[0]
print('Statement:', type(stmt).__name__)
call = stmt.expr
print('Call func:', call.func.id)
print('Call args:', len(call.args))
arg = call.args[0]
print('Arg is Call:', isinstance(arg, Call))
print('Arg func name:', arg.func.id)
"
```

**Expected Output**:
```
Statement: ExprStmt
Call func: tampil
Call args: 1
Arg is Call: True
Arg func name: panjenengan_len
```

---

## STEP 3: VERIFY SEMANTIC ANALYZER

**Tujuan**: Test symbol collection dan scope tracking

### 3.1 Analyze sample.myj
```powershell
python -c "
from mini_compiler.parser import parse_text
from mini_compiler.semantic import SemanticAnalyzer

src = open('sample.myj').read()
ast = parse_text(src)
sem = SemanticAnalyzer()
sem.analyze(ast)
print('Global variables:', sem.globals)
print('Defined functions:', list(sem.functions.keys()))
"
```

**Expected Output**:
```
Global variables: {'jeneng'}
Defined functions: ['salam', 'utama']
```

---

## STEP 4: VERIFY OPTIMIZER

**Tujuan**: Test constant folding

### 4.1 Test Constant Folding
```powershell
python -c "
from mini_compiler.parser import parse_text
from mini_compiler.optimizer import Optimizer
from mini_compiler.ast_nodes import Const

src = 'x = 2 + 3'
ast = parse_text(src)
opt = Optimizer()
opt_ast = opt.optimize(ast)
assign_stmt = opt_ast.statements[0]
value = assign_stmt.value
print('Optimized value type:', type(value).__name__)
print('Is Const:', isinstance(value, Const))
if isinstance(value, Const):
    print('Constant value:', value.value)
"
```

**Expected Output**:
```
Optimized value type: Const
Is Const: True
Constant value: 5
```

---

## STEP 5: VERIFY CODE GENERATION

**Tujuan**: Test Python code generation

### 5.1 Compile sample.myj
```powershell
python cli.py sample.myj
echo "Compilation result:"
type sample.py
```

**Expected**: 
- File `sample.py` created
- Contains valid Python code
- Keywords mapped: `tampil`→`print`, `inpute`→`input`, etc.

### 5.2 Verify Generated Code Syntax
```powershell
python -m py_compile sample.py
echo "sample.py compiled successfully (syntax OK)"
```

**Expected**: No error, compile successful

### 5.3 Show Mapping
```powershell
python -c "
from mini_compiler.lexer import BUILTINS
print('Built-in Mapping:')
for jawa, python in sorted(BUILTINS.items()):
    print(f'  {jawa:20} -> {python}')
"
```

**Expected Output**:
```
Built-in Mapping:
  gawe_int               -> int
  gawe_list              -> list
  gawe_str               -> str
  inpute                 -> input
  panjenengan_len        -> len
  tampil                 -> print
```

---

## STEP 6: VERIFY EXECUTION

**Tujuan**: Test hasil compile bisa dijalankan

### 6.1 Run sample.myj → sample.py
```powershell
echo "Test 1: With input"
echo "Erlan" | python sample.py
echo ""
echo "Test 2: With empty input"
echo "" | python sample.py
```

**Expected Output**:
```
Test 1: With input
Mlebet jeneng:
Sugeng rawuh saka Yogyakarta

Test 2: With empty input
Mlebet jeneng:
Ora ono jeneng
```

### 6.2 Run Fibonacci Example
```powershell
python cli.py examples/fib.myj
python examples/fib.py
```

**Expected Output**:
```
Fibonacci Sequence (first 8 numbers):
0
1
1
2
3
5
8
13
```

### 6.3 Run Grade Checker
```powershell
python cli.py examples/grader.myj
python examples/grader.py
```

**Expected Output**:
```
=== Score Checker ===
Score 92:
Grade: A - Excellent!
Score 78:
Grade: B - Good
Score 60:
Grade: D - Pass
```

---

## STEP 7: VERIFY TESTING

**Tujuan**: Run unit test

### 7.1 Show Test Code
```powershell
type tests/test_compile.py
```

### 7.2 Run Test
```powershell
python -m pytest tests/test_compile.py -v
```

**Expected Output**:
```
tests/test_compile.py::test_compile_sample PASSED [100%]
============================== 1 passed in 0.28s ==============================
```

---

## STEP 8: VERIFY PACKAGING

**Tujuan**: Test standalone executable

### 8.1 Show Executable Exists
```powershell
ls dist/cli.exe
```

### 8.2 Run Executable
```powershell
.\dist\cli.exe sample.myj
echo "Generated sample.py with exe:"
type sample.py | head -3
```

**Expected**: 
- `dist\cli.exe` exists
- Generates `sample.py` successfully
- No Python required to run

### 8.3 Recompile with Exe (optional)
```powershell
# Clean old
rm examples/fib.py

# Compile with exe
.\dist\cli.exe examples/fib.myj

# Run result
python examples/fib.py
```

---

## STEP 9: VERIFY DOCUMENTATION

### 9.1 Check Documentation Files
```powershell
ls -Name *.md
```

**Expected**: 7+ .md files ada
- README.md
- language_spec.md
- GRAMMAR.md
- SYMBOL_TABLE.md
- PRESENTASI_DOSEN.md
- NARASI_VIDEO_LENGKAP.md
- INSTRUKSI_REKAM_VIDEO.md

### 9.2 View Spec
```powershell
type language_spec.md | head -20
```

### 9.3 View Grammar
```powershell
type GRAMMAR.md
```

---

## STEP 10: FULL PIPELINE TEST

**Complete workflow dari source hingga execution**

```powershell
echo "=== FULL PIPELINE TEST ==="
echo ""

echo "[1] Show source"
type sample.myj
echo ""

echo "[2] Compile with Python"
python cli.py sample.myj
echo ""

echo "[3] Show generated"
echo "First 5 lines:"
type sample.py | head -5
echo ""

echo "[4] Execute with input"
echo "Testing with input 'John':"
echo "John" | python sample.py
echo ""

echo "[5] Execute with empty input"
echo "Testing with empty input:"
echo "" | python sample.py
echo ""

echo "[6] Test with exe"
echo "Compile with executable:"
.\dist\cli.exe examples/fib.myj
echo ""

echo "[7] Run fibonacci"
python examples/fib.py
echo ""

echo "[8] Run tests"
python -m pytest tests/test_compile.py -q
echo ""

echo "=== ALL TESTS COMPLETE ==="
```

**Expected**: All steps succeed without error

---

## TROUBLESHOOTING

### Error: "No module named mini_compiler"
**Fix**: Make sure you're in `c:\xampp\htdocs\UAS\mini_compiler` directory

### Error: "SyntaxError: Unexpected token"
**Fix**: Check indentation in `.myj` file - must use 4 spaces

### Error: "Python not found"
**Fix**: Use full path: `C:/Users/erlan/AppData/Local/Programs/Python/Python314/python.exe`

### Error: "pytest not found"
**Fix**: Install: `python -m pip install pytest`

---

## PASSING CRITERIA

✓ Lexer correctly tokenizes keywords and built-ins
✓ Parser builds valid AST nodes
✓ Semantic analyzer collects symbols
✓ Optimizer folds constants
✓ Code generator produces valid Python
✓ Generated code executes correctly
✓ Tests pass
✓ Executable works standalone
✓ Documentation present
✓ All 3 examples compile and run

---

## QUICK TEST COMMAND (copy-paste ready)

```powershell
cd c:\xampp\htdocs\UAS\mini_compiler; python cli.py sample.myj; python -c "from mini_compiler.semantic import SemanticAnalyzer; from mini_compiler.parser import parse_text; ast=parse_text(open('sample.myj').read()); sem=SemanticAnalyzer(); sem.analyze(ast); print('OK'); print('Functions:', list(sem.functions.keys())); print('Globals:', sem.globals)"; python -m pytest tests/test_compile.py -q; echo "All OK"
```

---

