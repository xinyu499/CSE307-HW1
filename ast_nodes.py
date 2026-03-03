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
        return f'BinaryOp(\'{self.operator}\', {self.n1}, {self.n2}'
    

class UnaryOp():
    def __init__(self, operator, var):
        self.operator = operator
        self.var = var

    
    def __repr__(self):
        return f'UnaryOp(\'{self.operator}\', Variable({self.var}))'


