from stations.station import Station

#Station where the chefs can throw away ingredients or dishes
class Bin(Station):
    def __init__(self, row, column):
        super().__init__(row, column)