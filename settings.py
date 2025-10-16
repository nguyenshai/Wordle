# settings.py
import pygame

pygame.font.init()

# Screen dimensions
WIDTH, HEIGHT = 1080, 720

# UI Sizing and Layout
TILE_SIZE = 70
TILE_SPACING = 5
GRID_START_X = (WIDTH - (5 * TILE_SIZE + 4 * TILE_SPACING)) // 2
GRID_START_Y = 60

KEY_WIDTH = 55
KEY_HEIGHT = 65
KEY_SPACING = 10

# Theme and Colors
THEME_LIGHT = {
    "BACKGROUND": "#FFFFFF", "TILE_TEXT": "#000000", "TILE_EMPTY_BG": "#FFFFFF",
    "TILE_EMPTY_BORDER": "#D3D6DA", "TILE_FILLED_BORDER": "#878a8c",
    "KEY_TEXT": "#000000", "KEY_DEFAULT_BG": "#D3D6DA",
    "FEEDBACK_BG": "#FFFFFF", "FEEDBACK_BORDER": "#000000",
}
THEME_DARK = {
    "BACKGROUND": "#121213", "TILE_TEXT": "#FFFFFF", "TILE_EMPTY_BG": "#121213",
    "TILE_EMPTY_BORDER": "#3A3A3C", "TILE_FILLED_BORDER": "#565758",
    "KEY_TEXT": "#FFFFFF", "KEY_DEFAULT_BG": "#818384",
    "FEEDBACK_BG": "#FFFFFF", "FEEDBACK_BORDER": "#000000",
}
THEMES = {"light": THEME_LIGHT, "dark": THEME_DARK}

# Fixed colors for guess results
GREEN = "#6aaa6B"
YELLOW = "#B59F3B"
GRAY = "#3A3A3C"

# Fonts
LETTER_FONT = pygame.font.Font(None, 68)
DISPLAY_FONT = pygame.font.Font(None, 32)
KEY_FONT = pygame.font.Font(None, 32)
DELETE_KEY_FONT = pygame.font.Font(None, 24)
TUTORIAL_TITLE_FONT = pygame.font.Font(None, 48)
TUTORIAL_BODY_FONT = pygame.font.Font(None, 28)
TUTORIAL_EXAMPLE_FONT = pygame.font.Font(None, 24)
CLOSE_FONT = pygame.font.Font(None, 40)

# Keyboard Layout
KEY_ROWS = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]