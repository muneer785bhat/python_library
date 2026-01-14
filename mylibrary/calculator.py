class Calculator:
    """Calculate class for basic math operations"""

    def add(self,a:float,b:float)->float:
        return a + b
    def subtract(self,a:float,b:float)->float:
        return a - b
    def divide(self,a:float,b:float)->float:
        if b==0:
            raise ValueError("cannot divide y zero")
        return a / b
    def multiply(self,a:float,b:float)->float:
        return a * b