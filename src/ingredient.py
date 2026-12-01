#Ingredient, with a name, a state, and whether it has been cooked or not
class Ingredient:
    #Name of the ingredients
    VALID_NAMES = ("tomato", "potato", "onion", "chorizo", "egg")
    #Name of the states of the ingredients
    VALID_STATES = ("raw", "chopped", "blended")

    def __init__(self, name: str, state: str = "raw", cooked: bool = False):
        if name not in self.VALID_NAMES:
            raise ValueError("Invalid ingredient name")
        self._name = name
        self._state = None
        self._cooked = None
        self.state = state
        self.cooked = cooked

    @property
    def name(self):
        return self._name

    @property
    def state(self):
        return self._state

    @state.setter
    def state(self, value: str):
        if type(value) != str or value not in self.VALID_STATES:
            raise ValueError("Invalid ingredient state.")
        self._state = value

    @property
    def cooked(self):
        return self._cooked

    @cooked.setter
    def cooked(self, value: bool):
        if type(value) != bool:
            raise ValueError("Cooked has to be a boolean.")
        self._cooked = value