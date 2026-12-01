#Kitchen of the game, it groups the layout, the two chefs, and the available recipes
class Kitchen:
    def __init__(self, layout, chef1, chef2, recipes):
        self._layout = layout
        self._recipes = recipes
        self._chef1 = chef1
        self._chef2 = chef2

    @property
    def layout(self):
        return self._layout

    @property
    def recipes(self):
        return self._recipes

    @property
    def chef1(self):
        return self._chef1

    @property
    def chef2(self):
        return self._chef2