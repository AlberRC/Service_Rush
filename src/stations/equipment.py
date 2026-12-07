import pyxel
from constants.constants import DISH_SPRITES, SPRITE_BANK, TILE_SIZE, COLOR_TRANSPARENT
from stations.ingredient_processor import IngredientProcessor

#Station that processes ingredients using a type of equipment
class Equipment(IngredientProcessor):
    def __init__(self, row, column, equipment_type, recipes):
        super().__init__(row, column)
        self.__equipment_type = None
        self.__preparation = None
        self.__recipes = recipes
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

    #Takes all the ingredients of a dish and turns them into the recipe they form,
    #or into a ruined preparation if they do not form any recipe of this equipment
    def cook(self, dish):
        ingredients = dish.take_ingredients()
        self.__preparation = "ruined"
        for recipe in self.__recipes:
            if recipe.matches(ingredients, self.__equipment_type):
                self.__preparation = recipe.name

    #A dish with ingredients leaves them in the empty equipment to be cooked.
    #An empty dish takes out the preparation that is ready
    def interact(self, chef):
        dish = chef.held_dish
        if dish is None:
            return
        if self.__preparation is None and dish.has_ingredients:
            self.cook(dish)
        elif self.__preparation is not None and dish.is_empty:
            dish.preparation = self.__preparation
            self.__preparation = None

    #Draws the finished preparation, or the ingredients if there is no preparation
    def draw(self, px_x, px_y):
        if self.__preparation is not None:
            u, v = DISH_SPRITES[self.__preparation]
            pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)
        else:
            super().draw(px_x, px_y)