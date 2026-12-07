#Base class for every station of the kitchen. A station is located by its row and column
class Station:
    def __init__(self, row, column):
        #Private attributes are created here, and then filled using the setters below
        self.__row = None
        self.__column = None
        self.row = row
        self.column = column

    @property
    def row(self):
        return self.__row

    @row.setter
    def row(self, value):
        self.__row = value

    @property
    def column(self):
        return self.__column

    @column.setter
    def column(self, value):
        self.__column = value
    #V#What happens when a chef presses the action key facing this station. By default nothing
    def interact(self, chef):
        pass

    #Draws what the station holds on top of its tile. By default it holds nothing
    def draw(self, px_x, px_y):
        pass