from .lexer import lex, BUILTINS
from .ast_nodes import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos]

    def next(self):
        t = self.tokens[self.pos]
        self.pos += 1
        return t

    def expect(self, type_):
        t = self.peek()
        if t.type != type_:
            raise SyntaxError(f'Expected {type_}, got {t.type} at line {t.line}')
        return self.next()

    def parse(self):
        stmts = []
        while self.peek().type != 'EOF':
            if self.peek().type == 'NEWLINE':
                self.next(); continue
            stmts.append(self.parse_stmt())
        return Program(stmts)

    def parse_stmt(self):
        t = self.peek()
        if t.type == 'DEF':
            return self.parse_funcdef()
        if t.type == 'IF':
            return self.parse_if()
        if t.type == 'WHILE':
            return self.parse_while()
        if t.type == 'RETURN':
            self.next()
            expr = self.parse_expr()
            return Return(expr)
        # assignment or expr
        expr = self.parse_expr()
        if self.peek().type == 'ASSIGN':
            self.next()
            value = self.parse_expr()
            return Assign(expr, value)
        return ExprStmt(expr)

    def parse_funcdef(self):
        # 'gawe' ID '(' params ')' ':' NEWLINE INDENT body DEDENT
        self.expect('DEF')
        name = self.expect('ID').value
        self.expect('LPAREN')
        params = []
        if self.peek().type != 'RPAREN':
            params.append(self.expect('ID').value)
            while self.peek().type == 'COMMA':
                self.next()
                params.append(self.expect('ID').value)
        self.expect('RPAREN')
        self.expect('COLON')
        if self.peek().type == 'NEWLINE':
            self.next()
        self.expect('INDENT')
        body = []
        while self.peek().type not in ('DEDENT', 'EOF'):
            if self.peek().type == 'NEWLINE':
                self.next(); continue
            body.append(self.parse_stmt())
        self.expect('DEDENT')
        return FunctionDef(name, params, body)

    def parse_if(self):
        self.expect('IF')
        cond = self.parse_expr()
        self.expect('COLON')
        if self.peek().type == 'NEWLINE':
            self.next()
        self.expect('INDENT')
        then_body = []
        while self.peek().type not in ('DEDENT', 'ELSE') and self.peek().type != 'EOF':
            if self.peek().type == 'NEWLINE':
                self.next(); continue
            then_body.append(self.parse_stmt())
        self.expect('DEDENT')
        else_body = None
        if self.peek().type == 'ELSE':
            # allow both mappings
            self.next()
            self.expect('COLON')
            if self.peek().type == 'NEWLINE':
                self.next()
            self.expect('INDENT')
            else_body = []
            while self.peek().type not in ('DEDENT', 'EOF'):
                if self.peek().type == 'NEWLINE':
                    self.next(); continue
                else_body.append(self.parse_stmt())
            self.expect('DEDENT')
        return If(cond, then_body, else_body)

    def parse_while(self):
        # 'nalika' Expression ':' NEWLINE INDENT body DEDENT
        self.expect('WHILE')
        cond = self.parse_expr()
        self.expect('COLON')
        if self.peek().type == 'NEWLINE':
            self.next()
        self.expect('INDENT')
        body = []
        while self.peek().type not in ('DEDENT', 'EOF'):
            if self.peek().type == 'NEWLINE':
                self.next(); continue
            body.append(self.parse_stmt())
        self.expect('DEDENT')
        return While(cond, body)

    # Very small expression parser (binary ops + calls + names + literals)
    def parse_expr(self):
        return self.parse_binary()

    def parse_binary(self, min_prec=0):
        left = self.parse_unary()
        while True:
            tok = self.peek()
            if tok.type == 'OP' or tok.type in ('<','>'):
                op = tok.value
            elif tok.type in ('AND','OR'):
                op = tok.type
            else:
                break
            prec = 10
            if prec < min_prec:
                break
            self.next()
            right = self.parse_binary(prec+1)
            left = BinaryOp(op, left, right)
        return left

    def parse_unary(self):
        t = self.peek()
        if t.type == 'OP' and t.value in ('-', '+'):
            op = self.next().value
            operand = self.parse_unary()
            return UnaryOp(op, operand)
        return self.parse_primary()

    def parse_primary(self):
        t = self.peek()
        if t.type == 'NUMBER':
            self.next();
            return Const(float(t.value) if '.' in t.value else int(t.value))
        if t.type == 'STRING':
            self.next();
            return Const(eval(t.value))
        if t.type == 'ID':
            name = self.next().value
            if self.peek().type == 'LPAREN':
                self.next()
                args = []
                if self.peek().type != 'RPAREN':
                    args.append(self.parse_expr())
                    while self.peek().type == 'COMMA':
                        self.next(); args.append(self.parse_expr())
                self.expect('RPAREN')
                return Call(Name(name), args)
            return Name(name)
        if t.type == 'LPAREN':
            self.next()
            expr = self.parse_expr()
            self.expect('RPAREN')
            return expr
        raise SyntaxError(f'Unexpected token {t}')

def parse_text(text):
    tokens = lex(text)
    p = Parser(tokens)
    return p.parse()
