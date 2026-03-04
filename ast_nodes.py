class IntLiteral():
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f'IntLiteral({self.value})'

class BoolLiteral():
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f'BoolLiteral({self.value})'
    
class Variable():
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f'Variable({self.value})'
    

class BinaryOp():
    def __init__(self, operator, n1, n2):
        self.operator = operator
        self.n1 = n1
        self.n2 = n2


    def __repr__(self):
        return f'BinaryOp(\'{self.operator}\', {self.n1}, {self.n2})'
    

class UnaryOp():
    def __init__(self, operator, var):
        self.operator = operator
        self.var = var

    
    def __repr__(self):
        return f'UnaryOp(\'{self.operator}\', {self.var})'


class Let():
    def __init__(self, recursive, name, parameter, boundex, bodyex):
        self.recursive = recursive
        self.name = name
        self.parameter = parameter
        self.boundex = boundex
        self.bodyex = bodyex

    def __repr__(self):
        if(self.recursive):
            return f'Let(rec ,{self.name}, {self.parameter}, {self.boundex}, {self.bodyex})'
        
        return f'Let({self.name}, {self.parameter}, {self.boundex}, {self.bodyex})'
    

class If():
    def __init__(self, var, then_expression, else_expression):
        self.var = var
        self.then_expression = then_expression
        self.else_expression = else_expression


    def __repr__(self):
        return f'If({self.var}, {self.then_expression}, {self.else_expression})'
    


class Fun():
    def __init__(self, parameters, body_ex):
        self.parameters = parameters
        self.body_ex = body_ex


    def __repr__(self):
        return f'Fun({self.parameters}, {self.body_ex})'
    


class App():
    def __init__(self, func_ex, arg_ex):
        self.func_ex = func_ex
        self.arg_ex = arg_ex


    def __repr__(self):
        return f'App({self.func_ex}, {self.arg_ex})'
        
        


        


        

