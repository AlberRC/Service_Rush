import pyxel

#Screen, HUD, and grid dimensions
FPS = 30
TILE_SIZE = 16
SCREEN_WIDTH = 192
SCREEN_HEIGHT = 176
SERVICE_BOARD_HEIGHT = 32
GRID_ROWS = 9
GRID_COLS = 12

#Match rules, order generation, and scoring
FIRST_ORDER_FRAMES = 3 * FPS
ORDER_INTERVAL_FRAMES = 15 * FPS
MAX_WAITING_ORDERS = 3
MAX_FAILURES = 3
BASE_LEVEL_ORDERS = 4
WRONG_DISH_PENALTY = 5

#Recipe points, penalties, and time limits (in seconds)
GAZPACHO_POINTS = 10
GAZPACHO_PENALTY = 5
GAZPACHO_TIME = 45

OMELETTE_POINTS = 12
OMELETTE_PENALTY = 6
OMELETTE_TIME = 45

BROKEN_EGGS_POINTS = 12
BROKEN_EGGS_PENALTY = 6
BROKEN_EGGS_TIME = 45

#Names and states of each ingredient
VALID_NAMES = ("tomato", "potato", "onion", "chorizo", "egg")
VALID_STATES = ("raw", "chopped", "blended")
#Ingredients that must be chopped before cooking
CHOPPABLE_NAMES = ("tomato", "potato", "onion", "chorizo")

#Kitchen map layout
LAYOUT_LEVEL = [
    ["onion", "egg", "chorizo", "worktop", "board", "worktop", "blender", "worktop", "worktop", "worktop", "worktop", "serve"],
    ["floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor"],
    ["floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor"],
    ["floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor"],
    ["wall", "pass", "wall", "pass", "wall", "bin", "wall", "pass", "wall", "wall", "pass", "wall"],
    ["floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor"],
    ["floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor"],
    ["floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor", "floor"],
    ["tomato", "potato", "worktop", "worktop", "worktop", "board", "worktop", "pan", "worktop", "plates", "worktop", "worktop"],
]

DRAWER_NAMES = ("onion", "egg", "chorizo", "tomato", "potato")
WALKABLE_TILE = "floor"

#Chef starting positions, movement repeat rate, and key bindings
CHEF1_START_ROW = 2
CHEF1_START_COL = 5
CHEF2_START_ROW = 6
CHEF2_START_COL = 5

MOVE_HOLD_FRAMES = 6
MOVE_REPEAT_FRAMES = 4

CHEF1_UP = pyxel.KEY_W
CHEF1_DOWN = pyxel.KEY_S
CHEF1_LEFT = pyxel.KEY_A
CHEF1_RIGHT = pyxel.KEY_D
CHEF1_ACTION = pyxel.KEY_LSHIFT

CHEF2_UP = pyxel.KEY_UP
CHEF2_DOWN = pyxel.KEY_DOWN
CHEF2_LEFT = pyxel.KEY_LEFT
CHEF2_RIGHT = pyxel.KEY_RIGHT
CHEF2_ACTION = pyxel.KEY_RSHIFT

#Pyxel palette color indices
COLOR_BLACK = 0
COLOR_GREY = 6
COLOR_WHITE = 7
COLOR_RED = 8
COLOR_ORANGE = 9
COLOR_YELLOW = 10
COLOR_GREEN = 11
COLOR_TRANSPARENT = 11
COLOR_LIGHT_BLUE = 12

#Sprite sheet coordinates
SPRITE_BANK = 0

TILE_SPRITES = {
    "floor": (0, 0),
    "wall": (64, 0),
    "worktop": (16, 0),
    "pass": (80, 0),
    "bin": (96, 0),
    "board": (128, 0),
    "blender": (144, 0),
    "pan": (160, 0),
    "serve": (112, 0),
    "plates": (64, 16),
    "onion": (176, 0),
    "egg": (192, 0),
    "chorizo": (208, 0),
    "tomato": (224, 0),
    "potato": (240, 0),
    "sink": (0, 16),
    "return": (16, 16),
}

EQUIPMENT_WORKING_SPRITES = {
    "blender": (144, 16),
    "pan": (160, 16),
}

CHEF_SPRITES = {
    1: {"down": (32, 0), "left": (32, 16), "right": (32, 32), "up": (32, 48)},
    2: {"down": (48, 0), "left": (48, 16), "right": (48, 32), "up": (48, 48)},
}

DISH_SPRITES = {
    "empty": (16, 32),
    "dirty": (0, 32),
    "ruined": (0, 48),
    "gazpacho": (16, 48),
    "spanish omelette": (16, 64),
    "broken eggs with chorizo": (16, 80),
}

INGREDIENT_SPRITES = {
    "onion": {"raw": (176, 16), "chopped": (176, 32)},
    "egg": {"raw": (192, 16)},
    "chorizo": {"raw": (208, 16), "chopped": (208, 32)},
    "tomato": {"raw": (224, 16), "chopped": (224, 32)},
    "potato": {"raw": (240, 16), "chopped": (240, 32)},
}

ICON_SPRITES = {
    "coin": (64, 64),
    "coin_shine": (64, 48),
    "alert": (80, 64),
    "check": (80, 80),
    "clock": (64, 80),
    "star_full": (32, 64),
    "star_empty": (32, 80),
    "heart_full": (48, 64),
    "heart_empty": (48, 80),
}

#Order ticket card layout
TICKET_WIDTH = 40
CARD_WIDTH = 38
CARD_TOP_HEIGHT = 12
CARD_BOTTOM_HEIGHT = 20
BAR_WIDTH = 34
BAR_HEIGHT = 2
CARD_DISH_X = 11
CARD_DISH_Y = 0
CARD_ING_STEP_X = 10
CARD_ING_Y = 10
CARD_CIRCLE_OFFSET_X = 8
CARD_CIRCLE_OFFSET_Y = 8
CARD_CIRCLE_RADIUS = 4
CARD_EQUIP_X = 13
CARD_EQUIP_Y = 23
CARD_EQUIP_SRC_OFFSET = 2
CARD_EQUIP_WIDTH = 13
CARD_EQUIP_HEIGHT = 8

#Top-right HUD layout (lives, level, score, and timer)
HUD_TOP_Y = 0
HUD_BOTTOM_Y = 16
HUD_HEART_START_X = 121
HUD_HEART_STEP_X = 13
HUD_STAR_X = 164
HUD_LEVEL_X = 181
HUD_LEVEL_Y = 5
HUD_COIN_X = 121
HUD_SCORE_X = 138
HUD_CLOCK_X = 156
HUD_TIME_X = 173
HUD_TEXT_BOTTOM_Y = 21

#Game-over banner layout
END_BOX_X = 36
END_BOX_Y = 84
END_BOX_WIDTH = 120
END_BOX_HEIGHT = 40