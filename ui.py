# ui.py
import pygame
import settings as s

class UI:
    def __init__(self):
        self.key_rects = {}
        self.key_colors = {}
        self.tutorial_close_rect = None
        self.toggle_rect = pygame.Rect(s.WIDTH - 80, 15, 50, 25)
        self.reset_key_colors("dark") # Initialize with a theme

    def reset_key_colors(self, theme):
        self.key_colors = {chr(c): s.THEMES[theme]["KEY_DEFAULT_BG"] for c in range(ord('A'), ord('Z') + 1)}

    def draw_all(self, screen, game, theme, show_tutorial):
        screen.fill(s.THEMES[theme]["BACKGROUND"])
        self._draw_grid(screen, game, theme)
        self._draw_keyboard(screen, theme)
        self._draw_feedback(screen, game, theme)
        self._draw_theme_toggle(screen, theme)
        if show_tutorial:
            self._draw_tutorial(screen)
        pygame.display.flip()

    def _draw_grid(self, screen, game, theme):
        theme_colors = s.THEMES[theme]
        for row in range(6):
            for col in range(5):
                tile_x = s.GRID_START_X + col * (s.TILE_SIZE + s.TILE_SPACING)
                tile_y = s.GRID_START_Y + row * (s.TILE_SIZE + s.TILE_SPACING)
                tile = pygame.Rect(tile_x, tile_y, s.TILE_SIZE, s.TILE_SIZE)

                if row < game.current_guess_row:
                    color = self._get_tile_color(game.guesses[row], game.solution, col)
                    pygame.draw.rect(screen, color, tile, border_radius=4)
                    letter_text = s.LETTER_FONT.render(game.guesses[row][col].upper(), True, s.THEME_DARK["TILE_TEXT"])
                    screen.blit(letter_text, letter_text.get_rect(center=tile.center))
                elif row == game.current_guess_row and col < len(game.current_guess_str):
                    pygame.draw.rect(screen, theme_colors["TILE_EMPTY_BG"], tile)
                    pygame.draw.rect(screen, theme_colors["TILE_FILLED_BORDER"], tile, 2, border_radius=4)
                    letter_text = s.LETTER_FONT.render(game.current_guess_str[col].upper(), True, theme_colors["TILE_TEXT"])
                    screen.blit(letter_text, letter_text.get_rect(center=tile.center))
                else:
                    pygame.draw.rect(screen, theme_colors["TILE_EMPTY_BG"], tile)
                    pygame.draw.rect(screen, theme_colors["TILE_EMPTY_BORDER"], tile, 2, border_radius=4)

    def _draw_keyboard(self, screen, theme):
        theme_colors = s.THEMES[theme]
        grid_height = 6 * (s.TILE_SIZE + s.TILE_SPACING)
        y_offset = s.GRID_START_Y + grid_height

        for i, row_str in enumerate(s.KEY_ROWS):
            x_offset = (s.WIDTH - (len(row_str) * (s.KEY_WIDTH + s.KEY_SPACING) - s.KEY_SPACING)) // 2
            for j, letter in enumerate(row_str):
                key_x = x_offset + j * (s.KEY_WIDTH + s.KEY_SPACING)
                key_y = y_offset + i * (s.KEY_HEIGHT + s.KEY_SPACING)
                key_rect = pygame.Rect(key_x, key_y, s.KEY_WIDTH, s.KEY_HEIGHT)
                self.key_rects[letter] = key_rect
                pygame.draw.rect(screen, self.key_colors[letter], key_rect, border_radius=5)
                key_text = s.KEY_FONT.render(letter, True, theme_colors["KEY_TEXT"] if self.key_colors[letter] != s.GRAY else s.THEME_DARK["TILE_TEXT"])
                screen.blit(key_text, key_text.get_rect(center=key_rect.center))

        # --- CORRECTED SPECIAL KEYS POSITIONING ---
        special_key_width = int(s.KEY_WIDTH * 1.5)
        # ENTER key is on the LEFT of the 3rd row
        enter_rect = pygame.Rect(self.key_rects['Z'].left - s.KEY_SPACING - special_key_width, self.key_rects['Z'].top, special_key_width, s.KEY_HEIGHT)
        # DELETE key is on the RIGHT of the 3rd row
        delete_rect = pygame.Rect(self.key_rects['M'].right + s.KEY_SPACING, self.key_rects['M'].top, special_key_width, s.KEY_HEIGHT)
        
        self.key_rects['ENTER'] = enter_rect
        self.key_rects['DELETE'] = delete_rect
        pygame.draw.rect(screen, theme_colors["KEY_DEFAULT_BG"], enter_rect, border_radius=5)
        pygame.draw.rect(screen, theme_colors["KEY_DEFAULT_BG"], delete_rect, border_radius=5)
        enter_text = s.KEY_FONT.render("ENTER", True, theme_colors["KEY_TEXT"])
        delete_text = s.DELETE_KEY_FONT.render("DELETE", True, theme_colors["KEY_TEXT"])
        screen.blit(enter_text, enter_text.get_rect(center=enter_rect.center))
        screen.blit(delete_text, delete_text.get_rect(center=delete_rect.center))

    def _draw_tutorial(self, screen):
        overlay = pygame.Surface((s.WIDTH, s.HEIGHT), pygame.SRCALPHA); overlay.fill((0, 0, 0, 180)); screen.blit(overlay, (0, 0))
        box_width, box_height = 550, 580
        box_rect = pygame.Rect((s.WIDTH - box_width) // 2, (s.HEIGHT - box_height) // 2, box_width, box_height)
        pygame.draw.rect(screen, s.THEME_DARK["BACKGROUND"], box_rect, border_radius=10)
        close_text = s.CLOSE_FONT.render("X", True, s.THEME_DARK["TILE_TEXT"])
        self.tutorial_close_rect = close_text.get_rect(center=(box_rect.right - 25, box_rect.top + 25))
        screen.blit(close_text, self.tutorial_close_rect)
        y_pos = box_rect.top + 40
        title_text = s.TUTORIAL_TITLE_FONT.render("How To Play", True, s.THEME_DARK["TILE_TEXT"])
        screen.blit(title_text, title_text.get_rect(centerx=box_rect.centerx, top=y_pos)); y_pos += 60
        lines = [ "Guess the Wordle in 6 tries.", "• Each guess must be a valid 5-letter word.", "• The color of the tiles will change to show how close", "  your guess was to the word." ]
        for line in lines:
            body_text = s.TUTORIAL_BODY_FONT.render(line, True, s.THEME_DARK["TILE_TEXT"]); screen.blit(body_text, (box_rect.left + 30, y_pos)); y_pos += 30 if "•" in line else 25
        y_pos += 20
        examples_text = s.TUTORIAL_BODY_FONT.render("Examples", True, s.THEME_DARK["TILE_TEXT"]); screen.blit(examples_text, (box_rect.left + 30, y_pos)); y_pos += 40
        self._draw_example_word(screen, "WORDY", 0, s.GREEN, box_rect.left + 50, y_pos)
        screen.blit(s.TUTORIAL_EXAMPLE_FONT.render("W is in the word and in the correct spot.", True, s.THEME_DARK["TILE_TEXT"]), (box_rect.left + 70, y_pos + s.TILE_SIZE + 5)); y_pos += s.TILE_SIZE + 35
        self._draw_example_word(screen, "LIGHT", 1, s.YELLOW, box_rect.left + 50, y_pos)
        screen.blit(s.TUTORIAL_EXAMPLE_FONT.render("I is in the word but in the wrong spot.", True, s.THEME_DARK["TILE_TEXT"]), (box_rect.left + 70, y_pos + s.TILE_SIZE + 5)); y_pos += s.TILE_SIZE + 35
        self._draw_example_word(screen, "ROGUE", 4, s.GRAY, box_rect.left + 50, y_pos)
        screen.blit(s.TUTORIAL_EXAMPLE_FONT.render("U is not in the word in any spot.", True, s.THEME_DARK["TILE_TEXT"]), (box_rect.left + 70, y_pos + s.TILE_SIZE + 5))

    def _draw_example_word(self, screen, word, colored_index, color, x, y):
        for i, letter in enumerate(word):
            tile = pygame.Rect(x + i * (s.TILE_SIZE + s.TILE_SPACING), y, s.TILE_SIZE, s.TILE_SIZE)
            if i == colored_index: pygame.draw.rect(screen, color, tile, border_radius=4)
            else: pygame.draw.rect(screen, s.THEME_DARK["TILE_EMPTY_BG"], tile); pygame.draw.rect(screen, s.THEME_DARK["TILE_EMPTY_BORDER"], tile, 2, border_radius=4)
            letter_text = s.LETTER_FONT.render(letter, True, s.THEME_DARK["TILE_TEXT"]); screen.blit(letter_text, letter_text.get_rect(center=tile.center))

    def _draw_theme_toggle(self, screen, theme):
        pygame.draw.rect(screen, s.THEMES[theme]["TILE_EMPTY_BORDER"], self.toggle_rect, border_radius=12)
        circle_pos = (self.toggle_rect.left + 12, self.toggle_rect.centery) if theme == "light" else (self.toggle_rect.right - 12, self.toggle_rect.centery)
        pygame.draw.circle(screen, s.THEMES[theme]["BACKGROUND"], circle_pos, 9)

    def update_keyboard_colors(self, guess, solution):
        for i, letter in enumerate(guess):
            upper_letter, current_color = letter.upper(), self.key_colors[letter.upper()]
            if letter == solution[i]: self.key_colors[upper_letter] = s.GREEN
            elif letter in solution and current_color != s.GREEN: self.key_colors[upper_letter] = s.YELLOW
            elif letter not in solution and current_color not in [s.GREEN, s.YELLOW]: self.key_colors[upper_letter] = s.GRAY

    def _get_tile_color(self, guess, solution, index):
        letter = guess[index]
        if letter == solution[index]: return s.GREEN
        if letter in solution:
            solution_count = solution.count(letter)
            green_count = sum(1 for i in range(5) if guess[i] == letter and solution[i] == letter)
            yellow_count_so_far = sum(1 for i in range(index) if guess[i] == letter and self._get_tile_color(guess, solution, i) == s.YELLOW)
            if yellow_count_so_far < solution_count - green_count: return s.YELLOW
        return s.GRAY

    def _draw_feedback(self, screen, game, theme):
        theme_colors = s.THEMES[theme]
        if game.feedback:
            feedback_text = s.DISPLAY_FONT.render(game.feedback, True, theme_colors["FEEDBACK_BORDER"])
            text_rect = feedback_text.get_rect(center=(s.WIDTH // 2, s.GRID_START_Y - 30))
            bg_rect = text_rect.inflate(20, 10)
            pygame.draw.rect(screen, theme_colors["FEEDBACK_BG"], bg_rect, border_radius=5)
            pygame.draw.rect(screen, theme_colors["FEEDBACK_BORDER"], bg_rect, 2, border_radius=5)
            screen.blit(feedback_text, text_rect)