from stations.station import Station
from match.dish import Dish


#Worktop or pass counter station capable of holding at most one dish at a time
class DishSurface(Station):
    def __init__(self, row: int, column: int):
        super().__init__(row, column)
        self.__content = None

    @property
    def content(self):
        return self.__content

    #Validates that the surface holds either None or a Dish instance
    @content.setter
    def content(self, value):
        if value is not None and not isinstance(value, Dish):
            raise TypeError("Surface content must be a Dish or None.")
        self.__content = value

    #True when no dish is currently resting on this surface
    @property
    def is_empty(self):
        return self.__content is None

    #Picks up, places, or pours ingredients between the chef's dish and the surface dish
    def interact(self, chef):
        dish = chef.held_dish
        if dish is None and not self.is_empty:
            chef.held_dish = self.content
            self.content = None
        elif dish is not None and self.is_empty:
            self.content = dish
            chef.held_dish = None
        elif dish is not None:
            dish.pour_into(self.content)

    #Draws the dish currently resting on the surface, if any
    def draw(self, px_x, px_y):
        if self.content is not None:
            self.content.draw(px_x, px_y)