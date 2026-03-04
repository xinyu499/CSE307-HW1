import ast_nodes

class Parser():
    def __init__(self, token):
        self.token = token
        self.position = 0

    def examine(self):
        if(self.position == len(self.token)):
            return None
        
        return self.token[self.position]
        

    def consume(self):
        if(self.position == len(self.token)):
            raise SyntaxError("Unexpected input at the end")
        
        res = self.token[self.position]
        self.position += 1
        return res
    

    def expect(self, t, value = None):
        if(self.examine().type == t and (value is None or self.examine().value == value)):
            return self.consume()
                
        n = self.examine()

        raise SyntaxError(f'Error at line:{n.line_number}, column:{n.column_number}, expects {value if value else t} but got {n.value}')
    

    def parse(self):
        return self.parse_expr()
    

    def parse_expr(self):
        cur = self.examine()
        if(cur.value == "let"):
            return self.parse_let_expr()
        elif(cur.value == "if"):
            return self.parse_if_expr()
        elif(cur.value == "fun"):
            return self.parse_fun_expr()
        
        return self.parse_or_expr()
    
    
    def parse_let_expr(self):
        recursive = False
        self.consume()
        if(self.examine().value == "rec"):
            self.consume()
            recursive = True
        name = self.expect('IDENTIFIER').value
        lst = []

        while(self.examine().type == "IDENTIFIER"):
            lst.append(self.examine().value)
            self.consume()
        
        self.expect("OPERATORS", "=")
        bound_expr = self.parse_expr()

        self.expect("KEYWORD", "in")
        body_expr = self.parse_expr()

        return ast_nodes.Let(recursive, name, lst, bound_expr, body_expr)
    

    def parse_if_expr(self):
    
        self.expect('KEYWORD', "if")
        if_st = self.parse_expr()

        self.expect('KEYWORD', "then")
        then_st = self.parse_expr()

        self.expect('KEYWORD', "else")
        else_st = self.parse_expr()

        return ast_nodes.If(if_st, then_st, else_st)
    

    def parse_fun_expr(self):
        self.expect("KEYWORD", "fun")
        
        lst = []

        while(self.examine().type == "IDENTIFIER"):
            lst.append(self.examine().value)
            self.consume()
        
        self.expect('OPERATORS', '->')
        body_expr = self.parse_expr()

        return ast_nodes.Fun(lst, body_expr)
    

    def parse_or_expr(self):
        a = self.parse_and_expr()
        
        while(self.examine() is not None and self.examine().value == "||" and not self.is_terminator(self.examine())):
            self.consume()
            right = self.parse_and_expr()
            a = ast_nodes.BinaryOp('||', a, right)

        return a


    def parse_and_expr(self):
        c = self.parse_comp_expr()
        
        while(self.examine() is not None and self.examine().value == "&&" and not self.is_terminator(self.examine())):
            self.consume()
            right = self.parse_comp_expr()
            c = ast_nodes.BinaryOp('&&', c, right)

        return c
    


    def parse_comp_expr(self):
        addition = self.parse_add_expr()
        comp_lst = ["<>", "<", ">", "<=", ">=", "="]

        while(self.examine() is not None and self.examine().value in comp_lst and not self.is_terminator(self.examine())):
            op = self.examine().value
            self.consume()
            right = self.parse_add_expr()
            addition = ast_nodes.BinaryOp(op, addition, right)

        return addition 
    

    def parse_add_expr(self):
        multiplication = self.parse_mult_expr()

        while(self.examine() is not None and (self.examine().value == "+" or self.examine().value == "-") and not self.is_terminator(self.examine())):
            op = self.examine().value
            self.consume()
            right = self.parse_mult_expr()
            multiplication = ast_nodes.BinaryOp(op,multiplication, right)

        return multiplication 
    

    def parse_mult_expr(self):
        unary = self.parse_unary_expr()

        while(self.examine() is not None and (self.examine().value == "*" or self.examine().value == "/") and not self.is_terminator(self.examine())):
            op = self.examine().value
            self.consume()
            right = self.parse_unary_expr()
            unary = ast_nodes.BinaryOp(op, unary, right)

        return unary
    
    
    def  parse_unary_expr(self):
        op = self.examine().value if self.examine() is not None else None

        if(op == "not" or op== "-"):
            self.consume()
            return ast_nodes.UnaryOp(op, self.parse_unary_expr())
        
        return self.parse_app_expr()
    

    def parse_app_expr(self):
        pri = self.parse_primary_expr()
        lst = ["INT", "BOOLEAN", "IDENTIFIER", "PARATHESIS"]

        while(self.examine() is not None and self.examine().type in lst and self.examine().value != ")"):
            pri2 = self.parse_primary_expr()
            pri = ast_nodes.App(pri, pri2)

        return pri
    

    
    def parse_primary_expr(self):

        tok = self.examine()

        if(tok.type == "INT"):
            val = self.consume().value
            return ast_nodes.IntLiteral(val)
        
        elif(tok.type == "BOOLEAN"):
            val = self.consume().value
            return ast_nodes.BoolLiteral(val)

        elif(tok.type == "IDENTIFIER"):
            val = self.consume().value
            return ast_nodes.Variable(val)     
        
        elif(tok.type == "PARATHESIS"):
            self.consume()
            expr = self.parse_expr()
            self.expect("PARATHESIS", ")")
            return expr
        
        raise SyntaxError(f'Invalid Token at line{tok.line_number}, column:{tok.column_number}')
    
    def is_terminator(self, tok):
        if(tok is None or tok.value == "in" or tok.value == "then" or tok.value == "else"):
            return True
        return False
