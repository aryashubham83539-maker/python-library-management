 

class Car:
    def __int__(self,color,design):
        self.color = color
        self.design = design

    def show(self):
        print(self.color)
        print(self.design)


obj = Car("white","dshs")
obj.show()