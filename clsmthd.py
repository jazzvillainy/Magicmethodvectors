class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

    @classmethod
    def new_square(cls, side_length):
         return cls(side_length, side_length)
         #print(cls.width)

square = Rectangle.new_square(5) 
print(square.width)

#it returns this same self perpetuating class instance, I think that's why it's called class method 
