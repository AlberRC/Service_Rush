from stations.station import Station

#Station where a dish can be left, and it can hold at most one dish at a time.
class DishSurface(Station):
    def __init__(self, row, column):
        super().__init__(row, column)
        self.__content = None

    @property
    def content(self):
        return self.__content

    @content.setter
    def content(self, value):
        self.__content = value

    @property
    def is_empty(self):
        return self.content is None

    #Empty-handed chef: picks up the dish. Chef with a dish: leaves it if the surface is free,
    #or empties its ingredients into the dish that is already there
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

    #Draws the dish that is on the surface
    def draw(self, px_x, px_y):
        if self.content is not None:
            self.content.draw(px_x, px_y)