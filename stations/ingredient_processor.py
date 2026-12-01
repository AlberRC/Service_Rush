import station

#Base class for stations that hold and process ingredients
class IngredientProcessor(station.Station):
    def __init__(self, row, column):
        super().__init__(row, column)
        self.__ingredients = []

    @property
    def ingredients(self):
        return list(self.__ingredients)