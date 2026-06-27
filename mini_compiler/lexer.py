import re

KEYWORDS = {
    'yen': 'IF', 'liyane': 'ELSE', 'nalika': 'WHILE', 'kanggo': 'FOR',
    'gawe': 'DEF', 'bali': 'RETURN', 'mandheg': 'BREAK', 'terus': 'CONTINUE',
    'saka': 'IMPORT', 'lan': 'AND', 'utawa': 'OR', 'ora': 'NOT',
    'ben': 'TRUE', 'ora_ben': 'FALSE', 'nil': 'NONE'
}

BUILTINS = {
    'tampil': 'print', 'panjenengan_len': 'len', 'gawe_list': 'list',
    'gawe_str': 'str', 'gawe_int': 'int', 'inpute': 'input'
}

TOKEN_SPEC = [
    ('NUMBER',   r'\d+(?:\.\d+)?'),
    ('STRING',   r'"([^"\\]|\\.)*"'),
    ('ID',       r'[A-Za-z_][A-Za-z0-9_]*'),
    ('NEWLINE',  r'\n'),
    ('SKIP',     r'[ \t]+'),
    ('OP',       r'==|!=|<=|>=|\+|\-|\*|/|%|<|>'),
    ('ASSIGN',   r'='),
    ('LPAREN',   r'\('),
    ('RPAREN',   r'\)'),
    ('COLON',    r':'),
    ('COMMA',    r','),
    ('COMMENT',  r'\#.*'),
]

MASTER_RE = re.compile('|'.join('(?P<%s>%s)' % pair for pair in TOKEN_SPEC))

class Token:
    def __init__(self, type_, value, line, col):
        self.type = type_
        self.value = value
        self.line = line
        self.col = col
    def __repr__(self):
        return f'Token({self.type}, {self.value})'

def lex(text):
    tokens = []
    line_num = 1
    line_start = 0
    pos = 0
    indent_stack = [0]
    at_line_start = True
    while pos < len(text):
        m = MASTER_RE.match(text, pos)
        if not m:
            # handle indent/dedent or unknown char
            ch = text[pos]
            if ch == '\r':
                pos += 1
                continue
            if ch == '\n':
                pos += 1
                tokens.append(Token('NEWLINE', '\n', line_num, pos-line_start))
                line_num += 1
                line_start = pos
                at_line_start = True
                continue
            raise SyntaxError(f'Unknown character {ch!r} at line {line_num}')
        kind = m.lastgroup
        value = m.group(kind)
        if kind == 'NEWLINE':
            # emit newline and compute indentation based on following spaces
            tokens.append(Token('NEWLINE', value, line_num, m.start()-line_start))
            pos = m.end()
            line_num += 1
            # compute indent by peeking ahead
            indent_match = re.match(r'[ \t]*', text[pos:])
            indent_str = indent_match.group(0)
            indent = len(indent_str.replace('\t', '    '))
            pos += len(indent_str)
            line_start = pos
            # if blank line (next is newline), skip producing indent/dedent
            if pos < len(text) and text[pos] == '\n':
                at_line_start = True
                continue
            if indent > indent_stack[-1]:
                indent_stack.append(indent)
                tokens.append(Token('INDENT', indent, line_num, 0))
            while indent < indent_stack[-1]:
                indent_stack.pop()
                tokens.append(Token('DEDENT', indent, line_num, 0))
            at_line_start = False
            continue
        elif kind == 'SKIP' or kind == 'COMMENT':
            # skip other spaces or comments
            pos = m.end()
            if kind == 'SKIP':
                at_line_start = False
            continue
        else:
            if kind == 'ID' and value in KEYWORDS:
                kind = KEYWORDS[value]
            tokens.append(Token(kind, value, line_num, m.start()-line_start))
            pos = m.end()
            at_line_start = False
    # close remaining dedents
    while len(indent_stack) > 1:
        indent_stack.pop()
        tokens.append(Token('DEDENT', 0, line_num, 0))
    tokens.append(Token('EOF', '', line_num, 0))
    return tokens
