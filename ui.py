# ui.py
import pygame
import settings as s

class UI:
    def __init__(self):
        self.key_rects = {}
        self.key_colors = {}
        self.tutorial_close_rect = None
        self.end_screen_close_rect = None
        self.play_again_button_rect = None
        self.exit_button_rect = None
        self.theme_toggle_rect = pygame.Rect(s.WIDTH - 90, 20, 60, 30)
        self.reset_key_colors("dark")

    def reset_key_colors(self, theme_name):
        default_color = s.THEMES[theme_name]["KEY_DEFAULT_BG"]
        self.key_colors = {chr(c): default_color for c in range(ord('A'), ord('Z') + 1)}

    def draw_all(self, screen, game_state, theme_name, show_tutorial):
        theme = s.THEMES[theme_name]
        screen.fill(theme["BACKGROUND"])
        
        self._draw_title(screen, theme)
        self._draw_grid(screen, game_state, theme)
        self._draw_keyboard(screen, theme_name)
        
        if game_state.feedback and not game_state.game_over:
            self._draw_feedback_toast(screen, game_state.feedback, theme)

        self._draw_theme_toggle(screen, theme_name)

        if show_tutorial:
            self._draw_tutorial(screen)
        elif game_state.game_over:
            self._draw_end_screen(screen, game_state, theme)

        pygame.display.flip()

    def _draw_title(self, screen, theme):
        title_surf = s.TITLE_FONT.render("WORDLE", True, theme["TEXT"])
        title_rect = title_surf.get_rect(centerx=s.WIDTH // 2, y=35)
        screen.blit(title_surf, title_rect)
        
    def _draw_grid(self, screen, game_state, theme):
        for row in range(s.GRID_ROWS):
            for col in range(s.GRID_COLS):
                tile_x = s.GRID_START_X + col * (s.TILE_SIZE + s.TILE_SPACING)
                tile_y = s.GRID_START_Y + row * (s.TILE_SIZE + s.TILE_SPACING)
                tile_rect = pygame.Rect(tile_x, tile_y, s.TILE_SIZE, s.TILE_SIZE)
                
                if row < game_state.guess_num:
                    guess = game_state.guesses[row]
                    color = self._get_tile_color(guess, game_state.solution, col)
                    pygame.draw.rect(screen, color, tile_rect, border_radius=5)
                    letter_surf = s.LETTER_FONT.render(guess[col].upper(), True, s.THEMES["dark"]["TEXT"])
                    screen.blit(letter_surf, letter_surf.get_rect(center=tile_rect.center))
                elif row == game_state.guess_num and col < len(game_state.current_guess):
                    pygame.draw.rect(screen, theme["TILE_EMPTY_BG"], tile_rect)
                    pygame.draw.rect(screen, theme["TILE_FILLED_BORDER"], tile_rect, 2, border_radius=5)
                    letter_surf = s.LETTER_FONT.render(game_state.current_guess[col].upper(), True, theme["TEXT"])
                    screen.blit(letter_surf, letter_surf.get_rect(center=tile_rect.center))
                else:
                    pygame.draw.rect(screen, theme["TILE_EMPTY_BG"], tile_rect)
                    pygame.draw.rect(screen, theme["TILE_EMPTY_BORDER"], tile_rect, 2, border_radius=5)

    def _draw_keyboard(self, screen, theme_name):
        theme = s.THEMES[theme_name]
        y_offset = s.KEYBOARD_START_Y

        for i, row_str in enumerate(s.KEY_ROWS_LAYOUT):
            row_width = len(row_str) * (s.KEY_WIDTH + s.KEY_SPACING) - s.KEY_SPACING
            x_offset = (s.WIDTH - row_width) // 2
            
            for j, letter in enumerate(row_str):
                key_x = x_offset + j * (s.KEY_WIDTH + s.KEY_SPACING)
                key_y = y_offset + i * (s.KEY_HEIGHT + s.KEY_SPACING)
                key_rect = pygame.Rect(key_x, key_y, s.KEY_WIDTH, s.KEY_HEIGHT)
                self.key_rects[letter] = key_rect
                
                color = self.key_colors.get(letter, theme["KEY_DEFAULT_BG"])
                pygame.draw.rect(screen, color, key_rect, border_radius=5)
                
                text_color = s.THEMES["dark"]["TEXT"] if color in [s.GREEN, s.YELLOW, s.GRAY] else theme["TEXT"]
                key_surf = s.KEY_FONT.render(letter, True, text_color)
                screen.blit(key_surf, key_surf.get_rect(center=key_rect.center))

        row2_y = y_offset + 2 * (s.KEY_HEIGHT + s.KEY_SPACING)
        row2_x_start = (s.WIDTH - (len(s.KEY_ROWS_LAYOUT[2]) * (s.KEY_WIDTH + s.KEY_SPACING) - s.KEY_SPACING)) // 2
        
        special_key_width = int(s.KEY_WIDTH * 1.5)
        enter_rect = pygame.Rect(row2_x_start - special_key_width - s.KEY_SPACING, row2_y, special_key_width, s.KEY_HEIGHT)
        delete_rect = pygame.Rect(self.key_rects['M'].right + s.KEY_SPACING, row2_y, special_key_width, s.KEY_HEIGHT)

        self.key_rects['ENTER'] = enter_rect
        self.key_rects['DELETE'] = delete_rect

        pygame.draw.rect(screen, theme["KEY_DEFAULT_BG"], enter_rect, border_radius=7)
        pygame.draw.rect(screen, theme["KEY_DEFAULT_BG"], delete_rect, border_radius=7)
        enter_surf = s.KEY_FONT.render("ENTER", True, theme["TEXT"])
        delete_surf = s.KEY_FONT.render("DELETE", True, theme["TEXT"])
        screen.blit(enter_surf, enter_surf.get_rect(center=enter_rect.center))
        screen.blit(delete_surf, delete_surf.get_rect(center=delete_rect.center))
        
    def _draw_popup_box(self, screen, width, height, theme):
        overlay = pygame.Surface((s.WIDTH, s.HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        box_rect = pygame.Rect((s.WIDTH - width) // 2, (s.HEIGHT - height) // 2, width, height)
        pygame.draw.rect(screen, theme["POPUP_BG"], box_rect, border_radius=10)
        return box_rect

    def _draw_close_button(self, screen, box_rect, theme):
        close_surf = s.CLOSE_FONT.render("X", True, theme["TEXT"])
        close_rect = close_surf.get_rect(center=(box_rect.right - 25, box_rect.top + 25))
        screen.blit(close_surf, close_rect)
        return close_rect

    def _draw_tutorial(self, screen):
        theme = s.THEMES["dark"]
        box_rect = self._draw_popup_box(screen, 550, 580, theme)
        self.tutorial_close_rect = self._draw_close_button(screen, box_rect, theme)

        y_pos = box_rect.top + 40
        title_surf = s.TUTORIAL_TITLE_FONT.render("How To Play", True, theme["TEXT"])
        screen.blit(title_surf, title_surf.get_rect(centerx=box_rect.centerx, top=y_pos)); y_pos += 60
        
        lines = ["Guess the Wordle in 6 tries.", "• Each guess must be a valid 5-letter word.", "• The color of the tiles will change to show how close", "  your guess was to the word."]
        for line in lines:
            body_surf = s.TUTORIAL_BODY_FONT.render(line, True, theme["TEXT"])
            screen.blit(body_surf, (box_rect.left + 30, y_pos)); y_pos += 30
        
        y_pos += 20
        examples_surf = s.TUTORIAL_BODY_FONT.render("Examples", True, theme["TEXT"])
        screen.blit(examples_surf, (box_rect.left + 30, y_pos)); y_pos += 45
        
        example_x_start = box_rect.left + 40
        # Example 1
        last_tile_rect = self._draw_example_word(screen, "WEARY", 0, s.GREEN, example_x_start, y_pos, theme)
        desc_surf1 = s.TUTORIAL_EXAMPLE_FONT.render("W is in the word and in the correct spot.", True, theme["TEXT"])
        screen.blit(desc_surf1, desc_surf1.get_rect(left=last_tile_rect.right + 15, centery=last_tile_rect.centery))
        y_pos += 65
        
        # Example 2
        last_tile_rect = self._draw_example_word(screen, "PILLS", 1, s.YELLOW, example_x_start, y_pos, theme)
        desc_surf2 = s.TUTORIAL_EXAMPLE_FONT.render("I is in the word but in the wrong spot.", True, theme["TEXT"])
        screen.blit(desc_surf2, desc_surf2.get_rect(left=last_tile_rect.right + 15, centery=last_tile_rect.centery))
        y_pos += 65
        
        # Example 3
        last_tile_rect = self._draw_example_word(screen, "VAGUE", 3, s.GRAY, example_x_start, y_pos, theme)
        desc_surf3 = s.TUTORIAL_EXAMPLE_FONT.render("U is not in the word in any spot.", True, theme["TEXT"])
        screen.blit(desc_surf3, desc_surf3.get_rect(left=last_tile_rect.right + 15, centery=last_tile_rect.centery))

    def _draw_example_word(self, screen, word, colored_index, color, x, y, theme):
        tile_size, tile_spacing = 45, 5
        last_rect = None
        for i, letter in enumerate(word):
            tile_rect = pygame.Rect(x + i * (tile_size + tile_spacing), y, tile_size, tile_size)
            if i == colored_index:
                pygame.draw.rect(screen, color, tile_rect, border_radius=4)
            else:
                pygame.draw.rect(screen, theme["TILE_EMPTY_BG"], tile_rect)
                pygame.draw.rect(screen, theme["TILE_EMPTY_BORDER"], tile_rect, 2, border_radius=4)
            letter_surf = pygame.font.Font(None, 45).render(letter, True, theme["TEXT"])
            screen.blit(letter_surf, letter_surf.get_rect(center=tile_rect.center))
            if i == len(word) - 1:
                last_rect = tile_rect
        return last_rect

    def _draw_end_screen(self, screen, game_state, theme):
        box_rect = self._draw_popup_box(screen, 550, 620, theme)
        self.end_screen_close_rect = self._draw_close_button(screen, box_rect, theme)

        y_pos = box_rect.top + 40
        feedback_surf = s.TUTORIAL_TITLE_FONT.render(game_state.feedback, True, theme["TEXT"])
        screen.blit(feedback_surf, feedback_surf.get_rect(centerx=box_rect.centerx, top=y_pos)); y_pos += 70
        
        self._draw_summary_grid(screen, game_state, box_rect.centerx, y_pos)
        y_pos += (game_state.guess_num * (35 + 5)) + 40

        button_width, button_height = 180, 50
        button_y = box_rect.bottom - button_height - 30
        
        self.play_again_button_rect = pygame.Rect(box_rect.centerx - button_width - 10, button_y, button_width, button_height)
        pygame.draw.rect(screen, s.GREEN, self.play_again_button_rect, border_radius=8)
        play_again_surf = s.BUTTON_FONT.render("Play Again", True, s.THEMES["dark"]["TEXT"])
        screen.blit(play_again_surf, play_again_surf.get_rect(center=self.play_again_button_rect.center))

        self.exit_button_rect = pygame.Rect(box_rect.centerx + 10, button_y, button_width, button_height)
        pygame.draw.rect(screen, theme["KEY_DEFAULT_BG"], self.exit_button_rect, border_radius=8)
        exit_surf = s.BUTTON_FONT.render("Exit", True, theme["TEXT"])
        screen.blit(exit_surf, exit_surf.get_rect(center=self.exit_button_rect.center))

    def _draw_summary_grid(self, screen, game_state, center_x, start_y):
        tile_size, tile_spacing = 35, 5
        grid_width = s.GRID_COLS * (tile_size + tile_spacing) - tile_spacing
        start_x = center_x - grid_width // 2

        for row in range(game_state.guess_num):
            guess = game_state.guesses[row]
            for col in range(s.GRID_COLS):
                tile_rect = pygame.Rect(start_x + col * (tile_size + tile_spacing), start_y + row * (tile_size + tile_spacing), tile_size, tile_size)
                color = self._get_tile_color(guess, game_state.solution, col)
                pygame.draw.rect(screen, color, tile_rect, border_radius=4)

    def _draw_theme_toggle(self, screen, theme_name):
        theme = s.THEMES[theme_name]
        pygame.draw.rect(screen, theme["TILE_EMPTY_BORDER"], self.theme_toggle_rect, border_radius=15)
        
        circle_pos = (self.theme_toggle_rect.left + 15, self.theme_toggle_rect.centery) if theme_name == "light" else (self.theme_toggle_rect.right - 15, self.theme_toggle_rect.centery)
        pygame.draw.circle(screen, theme["TEXT"], circle_pos, 10)

    def update_keyboard_colors(self, guess, solution):
        for i, char in enumerate(guess):
            upper_char = char.upper()
            current_color = self.key_colors.get(upper_char)

            if solution[i] == char:
                self.key_colors[upper_char] = s.GREEN
            elif char in solution and current_color != s.GREEN:
                self.key_colors[upper_char] = s.YELLOW
            elif char not in solution and current_color not in [s.GREEN, s.YELLOW]:
                self.key_colors[upper_char] = s.GRAY

    def _get_tile_color(self, guess, solution, index):
        char = guess[index]
        if char == solution[index]:
            return s.GREEN
        
        if char in solution:
            solution_count = solution.count(char)
            green_count = sum(1 for i in range(5) if guess[i] == char and solution[i] == char)
            yellow_indices = [i for i, c in enumerate(guess) if c == char and solution[i] != char]
            
            if index in yellow_indices:
                position_in_yellows = yellow_indices.index(index)
                if position_in_yellows < (solution_count - green_count):
                    return s.YELLOW
        return s.GRAY

    def _draw_feedback_toast(self, screen, message, theme):
        feedback_surf = s.FEEDBACK_FONT.render(message, True, theme["TEXT"])
        text_rect = feedback_surf.get_rect(center=(s.WIDTH // 2, s.GRID_START_Y - 35))
        bg_rect = text_rect.inflate(30, 20)
        
        pygame.draw.rect(screen, theme["POPUP_BG"], bg_rect, border_radius=8)
        pygame.draw.rect(screen, theme["TILE_EMPTY_BORDER"], bg_rect, 2, border_radius=8)
        screen.blit(feedback_surf, text_rect)