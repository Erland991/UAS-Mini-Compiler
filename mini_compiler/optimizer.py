from .ast_nodes import *

class Optimizer:
    def optimize(self, node):
        method = 'opt_' + node.__class__.__name__
        fn = getattr(self, method, self.generic)
        return fn(node)

    def generic(self, node):
        for k,v in node.__dict__.items():
            if isinstance(v, list):
                node.__dict__[k] = [self.optimize(x) if isinstance(x, Node) else x for x in v]
            elif isinstance(v, Node):
                node.__dict__[k] = self.optimize(v)
        return node

    def opt_BinaryOp(self, node):
        node.left = self.optimize(node.left)
        node.right = self.optimize(node.right)
        if isinstance(node.left, Const) and isinstance(node.right, Const):
            try:
                l = node.left.value; r = node.right.value
                if node.op == '+':
                    return Const(l + r)
                if node.op == '-':
                    return Const(l - r)
                if node.op == '*':
                    return Const(l * r)
                if node.op == '/':
                    return Const(l / r)
            except Exception:
                pass
        return node

    def opt_While(self, node):
        node.cond = self.optimize(node.cond)
        node.body = [self.optimize(x) if isinstance(x, Node) else x for x in node.body]
        return node

    def opt_If(self, node):
        node.cond = self.optimize(node.cond)
        node.then_body = [self.optimize(x) if isinstance(x, Node) else x for x in node.then_body]
        if node.else_body:
            node.else_body = [self.optimize(x) if isinstance(x, Node) else x for x in node.else_body]
        return node
