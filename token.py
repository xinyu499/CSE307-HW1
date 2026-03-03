class Token:

    def __init__(self, type, value, line_number, column_number):
        self.type = type
        self.value = value
        self.line_number = line_number
        self.column_number = column_number



    def __repr__(self):
        return f'Token({self.type}, {self.value}, line={self.line_number}, column={self.column_number})'