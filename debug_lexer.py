import sys
from mini_compiler.lexer import lex
def main():
    if len(sys.argv) < 2:
        print("Usage: python debug_lexer.py <file.myj>")
        return
    
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        source = f.read()
        
    print(f"--- Menganalisis token dari {sys.argv[1]} ---")
    tokens = lex(source)
    for t in tokens:
        print(f"Token(type='{t.type}', value='{t.value}', line={t.line})")

if __name__ == '__main__':
    main()
