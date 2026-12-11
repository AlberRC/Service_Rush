from stations.ingredient_processor import IngredientProcessor

#Station where chefs place raw ingredients to chop them before cooking
class ChoppingBoard(IngredientProcessor):
    def __init__(self, row: int, column: int):
        super().__init__(row, column)

    #Chops all choppable ingredients currently placed on the board
    def chop(self):
        for ingredient in self.ingredients:
            ingredient.chop()

    #Places and chops a dish's ingredients on an empty board, or collects them onto an empty dish
    def interact(self, chef):
        dish = chef.held_dish
        if dish is None:
            return
        if self.is_empty and dish.has_ingredients:
            self.add_ingredients(dish.take_ingredients())
            self.chop()
        elif not self.is_empty and dish.is_empty:
            dish.add_ingredients(self.take_ingredients())