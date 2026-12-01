import ingredient_processor

#Station where ingredients are chopped
class ChoppingBoard(ingredient_processor.IngredientProcessor):
    def __init__(self, row, column):
        super().__init__(row, column)