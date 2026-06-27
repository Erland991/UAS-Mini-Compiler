class Node:
    pass

class Program(Node):
    def __init__(self, statements):
        self.statements = statements

class FunctionDef(Node):
    def __init__(self, name, params, body):
        self.name = name
        self.params = params
        self.body = body

class Return(Node):
    def __init__(self, expr):
        self.expr = expr

class If(Node):
    def __init__(self, cond, then_body, else_body=None):
        self.cond = cond
        self.then_body = then_body
        self.else_body = else_body

class While(Node):
    def __init__(self, cond, body):
        self.cond = cond
        self.body = body

class ExprStmt(Node):
    def __init__(self, expr):
        self.expr = expr

class Assign(Node):
    def __init__(self, target, value):
        self.target = target
        self.value = value

class BinaryOp(Node):
    def __init__(self, op, left, right):
        self.op = op
        self.left = left
        self.right = right

class UnaryOp(Node):
    def __init__(self, op, operand):
        self.op = op
        self.operand = operand

class Call(Node):
    def __init__(self, func, args):
        self.func = func
        self.args = args

class Name(Node):
    def __init__(self, id_):
        self.id = id_

class Const(Node):
    def __init__(self, value):
        self.value = value
