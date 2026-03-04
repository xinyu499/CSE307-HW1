from token import Token 
import re


class LexicalError(Exception):
    pass


Token_Specs = [
    ('WHITESPACE', r'[ \t\n]+'),
    ('COMMENT', r'\(\*.*?\*\)'),
    ('INT', r'[0-9]+'),
    ('BOOLEAN', r'\btrue|false\b'),
    ("KEYWORD", r'\b(let|in|if|then|else|fun|rec|not)\b'),
    ('IDENTIFIER', r'[a-z][a-zA-Z0-9_]*'),
    ('OPERATORS', r'<=|>=|<>|&&|\|\||->|\+|-|\*|/|=|<|>'),
    ('PARATHESIS', r'\(|\)'),
    ('INVALID', r'.'),
]

token_rex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in Token_Specs)


def tokenize(source_code):

    line_count = 1
    line_start = 0
    tok = []

    if(source_code.count('(*') != source_code.count('*)')):
        raise LexicalError("Unterminated comment")

    for match in re.finditer(token_rex, source_code):
        type = match.lastgroup
        value = match.group()
        column = match.start() - line_start + 1
        
        if(type == 'WHITESPACE'):
            if '\n' in value:
                line_count += value.count('\n')
                line_start = match.end()

        elif type == 'COMMENT':
            pass

        elif type == "INVALID":
            raise LexicalError(f'Invalid input {value!r}\n at line:{line_count}, column:{column}') 
        else:
            tok.append(Token(type, value, line_count, column))
        

    return tok
        