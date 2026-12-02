from stations.ingredient_processor import IngredientProcessor

#Station where ingredients are chopped
class ChoppingBoard(IngredientProcessor):
    def __init__(self, row, column):
        super().__init__(row, column)