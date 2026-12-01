import station

#Station where the chefs can throw away ingredients or dishes
class Bin(station.Station):
    def __init__(self, row, column):
        super().__init__(row, column)