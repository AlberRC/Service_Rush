from stations.station import Station

#Station where the chefs can pick up clean dishes
class DishStack(Station):
    def __init__(self, row, column):
        super().__init__(row, column)