from .ast_nodes import *

class SemanticAnalyzer:
    def __init__(self):
        self.globals = set()
        self.functions = {}

    def analyze(self, node):
        method = 'analyze_' + node.__class__.__name__
        fn = getattr(self, method, self.generic)
        return fn(node)

    def generic(self, node):
        for attr in getattr(node, '__dict__', {}).values():
            if isinstance(attr, list):
                for n in attr:
                    if isinstance(n, Node):
                        self.analyze(n)
            elif isinstance(attr, Node):
                self.analyze(attr)

    def analyze_Program(self, node):
        for s in node.statements:
            self.analyze(s)

    def analyze_FunctionDef(self, node):
        self.functions[node.name] = node
        # new local scope omitted for brevity
        for s in node.body:
            self.analyze(s)

    def analyze_Assign(self, node):
        if isinstance(node.target, Name):
            self.globals.add(node.target.id)
        self.analyze(node.value)

    def analyze_If(self, node):
        self.analyze(node.cond)
        for s in node.then_body:
            self.analyze(s)
        if node.else_body:
            for s in node.else_body:
                self.analyze(s)

    def analyze_While(self, node):
        self.analyze(node.cond)
        for s in node.body:
            self.analyze(s)

    def analyze_ExprStmt(self, node):
        self.analyze(node.expr)

    def analyze_Call(self, node):
        # check for builtin mapping or function
        if isinstance(node.func, Name):
            pass
        for a in node.args:
            self.analyze(a)

    def analyze_Return(self, node):
        if node.expr:
            self.analyze(node.expr)
