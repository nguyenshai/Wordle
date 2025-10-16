# main.py
import pygame
import sys
import settings as s
from game import WordleGame
from ui import UI

def main():
    pygame.init()
    screen = pygame.display.set_mode((s.WIDTH, s.HEIGHT))
    pygame.display.set_caption("Wordle")
    
    clock = pygame.time.Clock()
    game = WordleGame()
    ui = UI()

    current_theme = "dark"
    show_tutorial = True
    running = True

    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if show_tutorial:
                if event.type == pygame.MOUSEBUTTONDOWN and ui.tutorial_close_rect and ui.tutorial_close_rect.collidepoint(event.pos):
                    show_tutorial = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    show_tutorial = False
                continue

            if event.type == pygame.KEYDOWN:
                if game.game_over:
                    if event.key == pygame.K_RETURN:
                        game.reset()
                        ui.reset_key_colors(current_theme)
                    continue

                if event.key == pygame.K_RETURN:
                    game.submit_guess()
                    if game.guesses[game.current_guess_row-1]:
                        ui.update_keyboard_colors(game.guesses[game.current_guess_row-1], game.solution)
                
                elif event.key == pygame.K_BACKSPACE:
                    game.remove_char_from_guess()
                
                elif pygame.K_a <= event.key <= pygame.K_z:
                    game.add_char_to_guess(pygame.key.name(event.key))

            if event.type == pygame.MOUSEBUTTONDOWN:
                if ui.toggle_rect.collidepoint(event.pos):
                    current_theme = "dark" if current_theme == "light" else "light"
                    default_bg = s.THEMES[current_theme]["KEY_DEFAULT_BG"]
                    for k, v in ui.key_colors.items():
                        if v in [s.THEMES["dark"]["KEY_DEFAULT_BG"], s.THEMES["light"]["KEY_DEFAULT_BG"]]:
                            ui.key_colors[k] = default_bg
                
                elif not game.game_over:
                    for key, rect in ui.key_rects.items():
                        if rect.collidepoint(event.pos):
                            if key == 'ENTER':
                                game.submit_guess()
                                if game.guesses[game.current_guess_row-1]:
                                    ui.update_keyboard_colors(game.guesses[game.current_guess_row-1], game.solution)
                            elif key == 'DELETE':
                                game.remove_char_from_guess()
                            elif key not in ['ENTER', 'DELETE']:
                                game.add_char_to_guess(key.lower())
                            break
        
        # Drawing
        ui.draw_all(screen, game, current_theme, show_tutorial)
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()