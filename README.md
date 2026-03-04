Xinyu He Student id:116048576
To run this program you need to include a file with the content you wish to parse and using terminal and run python main.py your_file_name

This program contains 5 files in total which includes:
1.token.py (This file creates the token class which will be used in the lexer)

2.lexer.py (This file uses regular expression to group all the tokens into their matching keyword it also includes a function tokenize() to turn source code into token)

3.ast_nodes.py (This file contains all the AST for all the variable types)

4.parser.py (This file uses the top-down parsing method and recursively calls on itself to parse the given source code)

5.main.py (This file extract and reads from the file provided in the command line argument and uses the tokenize function to turn the content inside the file into token and parse it using the Parser function then its turn them into AST and print it out)

