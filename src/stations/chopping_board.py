from stations.ingredient_processor import IngredientProcessor
class ChoppingBoard(IngredientProcessor):
    def __init__(self, row, column):
        super().__init__(row, column)

    #Chops all the ingredients on the board that can be chopped
    def chop(self):
        for ingredient in self.ingredients:
            ingredient.chop()

    #A dish with ingredients leaves them on an empty board and they are chopped.
    #An empty dish takes out what is on the board
    def interact(self, chef):
        dish = chef.held_dish
        if dish is None:
            return
        if self.is_empty and dish.has_ingredients:
            self.add_ingredients(dish.take_ingredients())
            self.chop()
        elif not self.is_empty and dish.is_empty:
            dish.add_ingredients(self.take_ingredients())