import random
import pyxel
from constants.constants import (FPS, SCREEN_WIDTH, SERVICE_BOARD_HEIGHT,
                                 COLOR_BLACK, COLOR_WHITE, COLOR_YELLOW, COLOR_TRANSPARENT,
                                 TICKET_WIDTH, MAX_FAILURES, MAX_WAITING_ORDERS,
                                 SPRITE_BANK, TILE_SIZE, ICON_SPRITES, BASE_LEVEL_ORDERS,
                                 ORDER_INTERVAL_FRAMES, FIRST_ORDER_FRAMES, WRONG_DISH_PENALTY,
                                 HUD_TOP_Y, HUD_BOTTOM_Y, HUD_HEART_START_X, HUD_HEART_STEP_X,
                                 HUD_STAR_X, HUD_LEVEL_X, HUD_LEVEL_Y, HUD_COIN_X,
                                 HUD_SCORE_X, HUD_CLOCK_X, HUD_TIME_X, HUD_TEXT_BOTTOM_Y)
from match.recipe import Recipe
from match.order import Order

#Top board managing active orders, score, lives, level progression, and match timer
class ServiceBoard:
    def __init__(self, recipes: list):
        if type(recipes) is not list or len(recipes) == 0:
            raise ValueError("Recipes must be a non-empty list.")
        for recipe in recipes:
            if not isinstance(recipe, Recipe):
                raise TypeError("All items in recipes must be Recipe instances.")

        self.__recipes = recipes[:]
        self.__orders = []
        self.__score = 0
        self.__failures = 0
        self.__level = 1
        self.__service_frames = 0
        self.__orders_spawned = 0
        self.__orders_resolved = 0
        self.__spawn_timer = FIRST_ORDER_FRAMES

    #Returns a copy of available recipes to avoid aliasing
    @property
    def recipes(self):
        return self.__recipes[:]

    #Returns a copy of active waiting orders to avoid aliasing
    @property
    def orders(self):
        return self.__orders[:]

    @property
    def score(self):
        return self.__score

    #Updates score ensuring it never drops below 0
    @score.setter
    def score(self, value: int):
        if type(value) is not int:
            raise TypeError("Score must be an integer.")
        self.__score = max(0, value)

    @property
    def failures(self):
        return self.__failures

    @failures.setter
    def failures(self, value: int):
        if type(value) is not int:
            raise TypeError("Failures has to be an integer.")
        if value < 0 or value > MAX_FAILURES:
            raise ValueError(f"Failures has to be between 0 and {MAX_FAILURES}.")
        self.__failures = value

    @property
    def level(self):
        return self.__level

    @level.setter
    def level(self, value: int):
        if type(value) is not int:
            raise TypeError("Level has to be an integer.")
        if value < 1:
            raise ValueError("Level has to be at least 1.")
        self.__level = value

    @property
    def service_frames(self):
        return self.__service_frames

    @service_frames.setter
    def service_frames(self, value: int):
        if type(value) is not int:
            raise TypeError("Service frames must be an integer.")
        self.__service_frames = max(0, value)

    #Elapsed match time in whole seconds (30 frames = 1 second)
    @property
    def calculate_seconds(self):
        return self.__service_frames // FPS

    #Total number of orders required to complete the current level
    @property
    def level_target(self):
        return BASE_LEVEL_ORDERS + (self.__level - 1)

    #True when the team reaches the maximum allowed failures
    @property
    def is_game_over(self):
        return self.__failures >= MAX_FAILURES

    #True when the match has ended
    @property
    def is_finished(self):
        return self.is_game_over

    #Advances active order timers and penalizes expired orders
    def update_orders(self):
        remaining_orders = []
        for order in self.__orders:
            order.remaining_frames -= 1
            if order.is_expired:
                self.score -= order.recipe.penalty
                if self.__failures < MAX_FAILURES:
                    self.__failures += 1
                self.__orders_resolved += 1
            else:
                remaining_orders.append(order)
        self.__orders = remaining_orders

    #Spawns a new random order when the spawn timer expires
    def spawn_orders(self):
        if self.__orders_spawned < self.level_target:
            if self.__spawn_timer > 0:
                self.__spawn_timer -= 1

            if self.__spawn_timer <= 0 and len(self.__orders) < MAX_WAITING_ORDERS:
                random_recipe = random.choice(self.__recipes)
                self.__orders.append(Order(random_recipe))
                self.__orders_spawned += 1
                self.__spawn_timer = ORDER_INTERVAL_FRAMES

    #Advances to the next level once all orders for the current level are resolved
    def check_next_level(self):
        if self.__orders_resolved >= self.level_target and len(self.__orders) == 0 and not self.is_finished:
            self.level += 1
            self.__orders_spawned = 0
            self.__orders_resolved = 0
            self.__spawn_timer = FIRST_ORDER_FRAMES

    #Validates a delivered dish against waiting orders and updates score or lives
    def deliver_dish(self, dish):
        if dish is None or dish.preparation is None:
            return False

        if dish.preparation == "ruined":
            self.score -= WRONG_DISH_PENALTY
            if self.failures < MAX_FAILURES:
                self.failures += 1
            return True

        #Search for the oldest matching order without using break
        index = 0
        found = False
        while index < len(self.__orders) and not found:
            current_order = self.__orders[index]
            if current_order.recipe.name == dish.preparation:
                self.score += current_order.recipe.points
                del self.__orders[index]
                self.__orders_resolved += 1
                found = True
            else:
                index += 1

        if not found:
            self.score -= WRONG_DISH_PENALTY
            if self.failures < MAX_FAILURES:
                self.failures += 1

        return True

    #Updates match clock, waiting orders, order spawning, and level transitions
    def update(self):
        if not self.is_finished:
            self.service_frames += 1
            self.update_orders()
            self.spawn_orders()
            self.check_next_level()

    #Draws active order tickets on the left and icons for lives, level, score, and time on the right
    def draw(self):
        pyxel.rect(0, 0, SCREEN_WIDTH, SERVICE_BOARD_HEIGHT, COLOR_BLACK)

        for i in range(len(self.__orders)):
            ticket_x = i * TICKET_WIDTH
            self.__orders[i].draw(ticket_x, 0)

        #Top-right row: remaining lives as hearts and current level with a star
        remaining_lives = MAX_FAILURES - self.failures
        for i in range(MAX_FAILURES):
            if i < remaining_lives:
                heart_key = "heart_full"
            else:
                heart_key = "heart_empty"
            heart_u, heart_v = ICON_SPRITES[heart_key]
            heart_x = HUD_HEART_START_X + i * HUD_HEART_STEP_X
            pyxel.blt(heart_x, HUD_TOP_Y, SPRITE_BANK,
                      heart_u, heart_v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)

        star_u, star_v = ICON_SPRITES["star_full"]
        pyxel.blt(HUD_STAR_X, HUD_TOP_Y, SPRITE_BANK,
                  star_u, star_v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)
        pyxel.text(HUD_LEVEL_X, HUD_LEVEL_Y, str(self.level), COLOR_YELLOW)

        # Bottom-right row: score with coin icon and elapsed seconds with clock icon
        coin_u, coin_v = ICON_SPRITES["coin"]
        pyxel.blt(HUD_COIN_X, HUD_BOTTOM_Y, SPRITE_BANK,
                  coin_u, coin_v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)
        pyxel.text(HUD_SCORE_X, HUD_TEXT_BOTTOM_Y, str(self.score), COLOR_WHITE)

        clock_u, clock_v = ICON_SPRITES["clock"]
        pyxel.blt(HUD_CLOCK_X, HUD_BOTTOM_Y, SPRITE_BANK,
                  clock_u, clock_v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)
        pyxel.text(HUD_TIME_X, HUD_TEXT_BOTTOM_Y, str(self.calculate_seconds), COLOR_WHITE)