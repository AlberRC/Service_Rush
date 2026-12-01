#Dish, that holds a list of ingredients and, once prepared, the preparation it became
class Dish:
    #All the possible preparation
    VALID_PREPARATIONS = (
        "gazpacho",
        "spanish omelette",
        "broken eggs with chorizo",
        "ruined"
    )

    def __init__(self):
        self._ingredients = []
        self._preparation = None

    @property
    def ingredients(self):
        return list(self._ingredients)

    @property
    def preparation(self):
        return self._preparation

    @preparation.setter
    def preparation(self, value: str):
        if value is not None and value not in self.VALID_PREPARATIONS:
            raise ValueError("Invalid preparation.")
        self._preparation = value

    #A dish is empty is it has no ingredients and you are not preparing anything
    @property
    def is_empty(self):
        return len(self._ingredients) == 0 and self._preparation is None

    #A dish is ready to serve it has prepared something and the dish is not ruined
    @property
    def is_ready_to_serve(self):
        return self._preparation is not None and self._preparation != "ruined"