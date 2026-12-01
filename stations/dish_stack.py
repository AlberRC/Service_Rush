import station

#Station where the chefs can pick up clean dishes
class DishStack(station.Station):
    def __init__(self, row, column):
        super().__init__(row, column)