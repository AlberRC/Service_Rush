FPS = 30
TILE_SIZE = 16
SCREEN_WIDTH = 192
SCREEN_HEIGHT = 176
SERVICE_BOARD_HEIGHT = 32

GRID_ROWS = 9
GRID_COLS = 12

MATCH_DURATION_SECONDS = 180
MATCH_DURATION_FRAMES = MATCH_DURATION_SECONDS * FPS
FIRST_ORDER_FRAMES = 3 * FPS
MAX_WAITING_ORDERS = 3
MAX_FAILURES = 3
BASE_LEVEL_ORDERS = 4

#The duration of each order is determined by each kind of dish
GAZPACHO_POINTS = 10
GAZPACHO_PENALTY = 5
GAZPACHO_TIME = 48

OMELETTE_POINTS = 12
OMELETTE_PENALTY = 6
OMELETTE_TIME = 60

BROKEN_EGGS_POINTS = 12
BROKEN_EGGS_PENALTY = 6
BROKEN_EGGS_TIME = 60


LAYOUT_LEVEL_1 = [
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

CHEF1_START_ROW = 2
CHEF1_START_COL = 5
CHEF2_START_ROW = 6
CHEF2_START_COL = 5