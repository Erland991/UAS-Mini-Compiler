from .ast_nodes import *
from .lexer import BUILTINS

class CodeGenerator:
    def __init__(self):
        self.lines = []
        self.indent = 0

    def emit(self, line=''):
        self.lines.append('    '*self.indent + line)

    def generate(self, node):
        method = 'gen_' + node.__class__.__name__
        fn = getattr(self, method, self.generic)
        return fn(node)

    def generic(self, node):
        raise NotImplementedError(node)

    def gen_Program(self, node):
        for s in node.statements:
            self.generate(s)
        return '\n'.join(self.lines)

    def gen_FunctionDef(self, node):
        params = ', '.join(node.params)
        self.emit(f'def {node.name}({params}):')
        self.indent += 1
        if not node.body:
            self.emit('pass')
        for s in node.body:
            self.generate(s)
        self.indent -= 1

    def gen_Return(self, node):
        expr = self.gen_expr(node.expr)
        self.emit(f'return {expr}')

    def gen_ExprStmt(self, node):
        self.emit(self.gen_expr(node.expr))

    def gen_Assign(self, node):
        target = self.gen_expr(node.target)
        value = self.gen_expr(node.value)
        self.emit(f'{target} = {value}')

    def gen_If(self, node):
        cond = self.gen_expr(node.cond)
        self.emit(f'if {cond}:')
        self.indent += 1
        for s in node.then_body:
            self.generate(s)
        self.indent -= 1
        if node.else_body:
            self.emit('else:')
            self.indent += 1
            for s in node.else_body:
                self.generate(s)
            self.indent -= 1

    def gen_While(self, node):
        cond = self.gen_expr(node.cond)
        self.emit(f'while {cond}:')
        self.indent += 1
        for s in node.body:
            self.generate(s)
        self.indent -= 1

    def gen_expr(self, node):
        if isinstance(node, Const):
            return repr(node.value)
        if isinstance(node, Name):
            return node.id
        if isinstance(node, BinaryOp):
            return f'({self.gen_expr(node.left)} {node.op} {self.gen_expr(node.right)})'
        if isinstance(node, UnaryOp):
            return f'({node.op}{self.gen_expr(node.operand)})'
        if isinstance(node, Call):
            func = node.func.id if isinstance(node.func, Name) else self.gen_expr(node.func)
            # map builtins
            func = BUILTINS.get(func, func)
            args = ', '.join(self.gen_expr(a) for a in node.args)
            return f'{func}({args})'
        raise NotImplementedError(node)
