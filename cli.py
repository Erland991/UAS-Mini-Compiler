import sys
from mini_compiler.parser import parse_text
from mini_compiler.semantic import SemanticAnalyzer
from mini_compiler.optimizer import Optimizer
from mini_compiler.codegen import CodeGenerator

def compile_source(text):
    ast = parse_text(text)
    sem = SemanticAnalyzer()
    sem.analyze(ast)
    opt = Optimizer()
    ast = opt.optimize(ast)
    gen = CodeGenerator()
    py = gen.generate(ast)
    return py

def main(argv):
    if len(argv) < 2:
        print('Usage: python cli.py file.myj')
        return
    path = argv[1]
    with open(path, 'r', encoding='utf-8') as f:
        src = f.read()
    py = compile_source(src)
    out = path.rsplit('.',1)[0] + '.py'
    with open(out, 'w', encoding='utf-8') as f:
        f.write(py)
    print('Wrote', out)

if __name__ == '__main__':
    main(sys.argv)
