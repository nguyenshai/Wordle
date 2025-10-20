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
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # --- Xử lý sự kiện dựa trên trạng thái game ---

            # 1. Nếu màn hình hướng dẫn đang hiển thị
            if show_tutorial:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if ui.tutorial_close_rect and ui.tutorial_close_rect.collidepoint(event.pos):
                        show_tutorial = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    show_tutorial = False
                continue

            # 2. Nếu game đã kết thúc
            elif game.game_over:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    # Nút Chơi Lại
                    if ui.play_again_button_rect and ui.play_again_button_rect.collidepoint(event.pos):
                        game.reset()
                        ui.reset_key_colors(current_theme)
                    # Nút Thoát
                    elif ui.exit_button_rect and ui.exit_button_rect.collidepoint(event.pos):
                        running = False
                    # Nút 'X' trên màn hình kết thúc
                    elif ui.end_screen_close_rect and ui.end_screen_close_rect.collidepoint(event.pos):
                        running = False
                continue

            # 3. Nếu đang trong game
            else:
                # Xử lý sự kiện bàn phím vật lý
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        game.submit_guess()
                        if game.guesses[game.guess_num - 1]:
                            ui.update_keyboard_colors(game.guesses[game.guess_num - 1], game.solution)
                    elif event.key == pygame.K_BACKSPACE:
                        game.remove_char()
                    elif pygame.K_a <= event.key <= pygame.K_z:
                        char = pygame.key.name(event.key)
                        game.add_char(char)

                # Xử lý sự kiện click chuột
                if event.type == pygame.MOUSEBUTTONDOWN:
                    # Nút chuyển theme
                    if ui.theme_toggle_rect.collidepoint(event.pos):
                        current_theme = "dark" if current_theme == "light" else "light"
                        default_bg = s.THEMES[current_theme]["KEY_DEFAULT_BG"]
                        for k, v in ui.key_colors.items():
                            if v in [s.THEMES["dark"]["KEY_DEFAULT_BG"], s.THEMES["light"]["KEY_DEFAULT_BG"]]:
                                ui.key_colors[k] = default_bg
                    
                    # Bàn phím ảo
                    for key, rect in ui.key_rects.items():
                        if rect.collidepoint(event.pos):
                            if key == 'ENTER':
                                game.submit_guess()
                                if game.guesses[game.guess_num - 1]:
                                    ui.update_keyboard_colors(game.guesses[game.guess_num - 1], game.solution)
                            elif key == 'DELETE':
                                game.remove_char()
                            else: # Các phím chữ cái
                                game.add_char(key.lower())
                            break
        
        # Vẽ mọi thứ lên màn hình
        ui.draw_all(screen, game, current_theme, show_tutorial)
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()