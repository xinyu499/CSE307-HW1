import sys
import lexer
import parser

if(len(sys.argv) > 1):
    file_name = sys.argv[1]
else:
    print("No file is inputed")
    sys.exit()


with open(file_name, "r") as f:
    content = f.read()

try:
    tok = lexer.tokenize(content)
    pars = parser.Parser(tok)
    asts = pars.parse()
    print(asts)

except lexer.LexicalError as e:
    print(f'Lexical Error: {e}')
except SyntaxError as e:
    print(f'Syntax Error: {e}')


