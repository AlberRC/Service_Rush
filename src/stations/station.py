from constants.constants import GRID_ROWS, GRID_COLS


#Base superclass for all fixed stations located on the kitchen grid
class Station:
    def __init__(self, row: int, column: int):
        if type(row) is not int:
            raise TypeError("Row has to be an integer.")
        if row < 0 or row >= GRID_ROWS:
            raise ValueError("Row out of kitchen bounds.")

        if type(column) is not int:
            raise TypeError("Column has to be an integer.")
        if column < 0 or column >= GRID_COLS:
            raise ValueError("Column out of kitchen bounds.")

        self.__row = row
        self.__column = column

    @property
    def row(self):
        return self.__row

    @property
    def column(self):
        return self.__column

    #Handles chef interaction when facing this station
    def interact(self, chef):
        pass

    #Renders station contents on top of the tile
    def draw(self, px_x, px_y):
        pass