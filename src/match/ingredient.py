from constants.constants import (VALID_NAMES, VALID_STATES, CHOPPABLE_NAMES)

#Ingredient entity with a name, processing state, and cooked status
class Ingredient:
    def __init__(self, name: str, state: str = "raw", cooked: bool = False):
        if type(name) is not str:
            raise TypeError("Ingredient name must be a string.")
        if name not in VALID_NAMES:
            raise ValueError("Invalid ingredient name.")

        self.__name = name
        self.__state = None
        self.__cooked = None

        #Validate initial state through setters
        self.state = state
        self.cooked = cooked

    @property
    def name(self):
        return self.__name

    @property
    def state(self):
        return self.__state

    @state.setter
    def state(self, value: str):
        if type(value) is not str:
            raise TypeError("Ingredient state has to be a string.")
        if value not in VALID_STATES:
            raise ValueError("Invalid ingredient state.")
        self.__state = value

    @property
    def cooked(self):
        return self.__cooked

    @cooked.setter
    def cooked(self, value: bool):
        if type(value) is not bool:
            raise TypeError("Cooked status has to be a boolean.")
        self.__cooked = value

    #True if this ingredient can be cut on a chopping board
    @property
    def is_choppable(self):
        return self.__name in CHOPPABLE_NAMES

    #True when the ingredient is ready to enter cooking equipment
    @property
    def is_ready(self):
        return not self.is_choppable or self.__state == "chopped"

    #Chops the ingredient if it is raw and choppable
    def chop(self):
        if self.is_choppable and self.__state == "raw":
            self.state = "chopped"