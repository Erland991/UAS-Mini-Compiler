Grammar (BNF-like) for Bahasa Jawa Mini Language

Program      ::= Statement*
Statement    ::= FunctionDef | IfStmt | WhileStmt | SimpleStmt NEWLINE
FunctionDef  ::= 'gawe' ID '(' [ParamList] ')' ':' NEWLINE INDENT Statement* DEDENT
ParamList    ::= ID (',' ID)*
IfStmt       ::= 'yen' Expression ':' NEWLINE INDENT Statement* DEDENT ['liyane' ':' NEWLINE INDENT Statement* DEDENT]
WhileStmt    ::= 'nalika' Expression ':' NEWLINE INDENT Statement* DEDENT
SimpleStmt   ::= Assignment | Expr
Assignment   ::= Name '=' Expr
Expr         ::= Call | BinaryExpr | UnaryExpr | Primary
Call         ::= Name '(' [ArgList] ')'
ArgList      ::= Expr (',' Expr)*
Primary      ::= NUMBER | STRING | Name | '(' Expr ')'
BinaryExpr   ::= Expr OP Expr
UnaryExpr    ::= ('+'|'-'|'ora') Expr

Tokens and indentation follow Python-like rules.
