class Car:
    """
    class: Car
    Attributes: make, model, year, price
    Methods: add a feature (changes the price)
    """
    
    def __init__(self, make, model, year = 2019, price= 25000):
        """
        Constructor creates the given make/model
        and optionally year and price
        """
        
        if not isinstance(make, str) or not isinstance(model, str):
            raise TypeError("make or model is not string")
        
        self.make = make
        self.model = model
        
        if year < 1996:
            raise ValueError("year should be greater than 1996")
        
        self.year = year
        
        
        if price < 0:
            raise ValueError("price can not be a neg number")
            
        self.price = price
        
        
        
    def add_feature(self, item):
        if item == "heated seats":
            self.price += 200
        elif item == "power steering":
            self.price +=35
        else:
            raise ValueError("unknown item")