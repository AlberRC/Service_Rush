from stations.ingredient_processor import IngredientProcessor

#Station that processes ingredients using a type of equipment
class Equipment(IngredientProcessor):
    def __init__(self, row, column, equipment_type):
        super().__init__(row, column)
        self.__equipment_type = None
        self.__preparation = None
        self.equipment_type = equipment_type

    @property
    def equipment_type(self):
        return self.__equipment_type

    @equipment_type.setter
    def equipment_type(self, value):
        self.__equipment_type = value

    @property
    def preparation(self):
        return self.__preparation

    @preparation.setter
    def preparation(self, value):
        self.__preparation = value