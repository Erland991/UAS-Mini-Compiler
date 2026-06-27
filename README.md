Mini Compiler (Bahasa Jawa - Yogyakarta)

Project minimal compiler pipeline in Python:
- Lexer
- Parser -> Parse Tree
- AST
- Semantic Analysis
- Optimizer (simple constant folding)
- Code Generation -> Python

Usage:
```
python cli.py sample.myj
```
This will generate `sample.py` in the same folder.

To run the generated Python program:
```
python sample.py
```

To run the packaged executable:
```
dist\cli.exe sample.myj
```

To run tests:
```
python -m pytest tests/test_compile.py
```

To rebuild the executable (requires PyInstaller):
```
python -m pip install pyinstaller
python package.py
```

See `sample.myj` for example source.
