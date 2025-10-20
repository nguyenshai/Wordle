# settings.py
import pygame

pygame.font.init()

WIDTH, HEIGHT = 600, 810

TILE_SIZE = 75
TILE_SPACING = 7
GRID_COLS, GRID_ROWS = 5, 6
GRID_WIDTH = GRID_COLS * TILE_SIZE + (GRID_COLS - 1) * TILE_SPACING
GRID_START_X = (WIDTH - GRID_WIDTH) // 2
GRID_START_Y = 100

# -- Giao diện Bàn phím --
KEY_WIDTH = 50
KEY_HEIGHT = 55
KEY_SPACING = 5
KEY_ROWS_LAYOUT = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
KEYBOARD_START_Y = GRID_START_Y + (GRID_ROWS * TILE_SIZE + (GRID_ROWS - 1) * TILE_SPACING) + 40

# -- Themes và Màu sắc --
THEME_LIGHT = {
    "BACKGROUND": "#FFFFFF", "TEXT": "#000000", "TILE_EMPTY_BG": "#FFFFFF",
    "TILE_EMPTY_BORDER": "#D3D6DA", "TILE_FILLED_BORDER": "#878a8c",
    "KEY_DEFAULT_BG": "#D3D6DA", "POPUP_BG": "#F0F0F0",
}
THEME_DARK = {
    "BACKGROUND": "#121213", "TEXT": "#FFFFFF", "TILE_EMPTY_BG": "#121213",
    "TILE_EMPTY_BORDER": "#3A3A3C", "TILE_FILLED_BORDER": "#565758",
    "KEY_DEFAULT_BG": "#818384", "POPUP_BG": "#2C2C2E",
}
THEMES = {"light": THEME_LIGHT, "dark": THEME_DARK}

# Màu sắc kết quả (không đổi)
GREEN = "#6aaa6B"
YELLOW = "#B59F3B"
GRAY = "#3A3A3C"

# -- Font chữ (điều chỉnh cho phù hợp màn hình mới) --
pygame.font.init()
TITLE_FONT = pygame.font.Font(None, 70)
LETTER_FONT = pygame.font.Font(None, 68)
FEEDBACK_FONT = pygame.font.Font(None, 32)
KEY_FONT = pygame.font.Font(None, 34)
TUTORIAL_TITLE_FONT = pygame.font.Font(None, 48)
TUTORIAL_BODY_FONT = pygame.font.Font(None, 28)
TUTORIAL_EXAMPLE_FONT = pygame.font.Font(None, 24)
BUTTON_FONT = pygame.font.Font(None, 36)
CLOSE_FONT = pygame.font.Font(None, 40)