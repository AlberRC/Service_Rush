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