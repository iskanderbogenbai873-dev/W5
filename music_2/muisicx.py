import pygame
import os
import sys


pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 1000, 1000
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Music Player")

font_title = pygame.font.SysFont("Arial", 36, bold=True)
font_text = pygame.font.SysFont("Arial", 24)


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 102, 204)
GRAY = (200, 200, 200)

music_folder = "music"  
playlist = []

try:
    for file in os.listdir(music_folder):
        if file.endswith(".mp3") :
            playlist.append(os.path.join(music_folder, file))
except FileNotFoundError:
    print(f"Ошибка: Не найдена папка '{music_folder}'. Создайте её и добавьте туда музыку.")
    sys.exit()

if not playlist:
    print("Ошибка: В папке 'music' нет аудиофайлов (.mp3 или .wav).")
    sys.exit()

current_track_index = 0
is_playing = False

def draw_text(text, font, color, x, y):
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))



running = True
while running:
    
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
           
            if event.key == pygame.K_q:
                running = False

            
            elif event.key == pygame.K_p:
                if not is_playing:
                   
                    if not pygame.mixer.music.get_busy():
                        pygame.mixer.music.load(playlist[current_track_index])
                        pygame.mixer.music.play()
                    else:
                        pygame.mixer.music.unpause()  
                    is_playing = True
                else:
                    pygame.mixer.music.pause()  
                    is_playing = False

           
            elif event.key == pygame.K_s:
                pygame.mixer.music.stop()
                is_playing = False

            elif event.key == pygame.K_n:
                
                current_track_index = (current_track_index + 1) % len(playlist)
                pygame.mixer.music.load(playlist[current_track_index])
                pygame.mixer.music.play()
                is_playing = True

            elif event.key == pygame.K_b:
                
                current_track_index = (current_track_index - 1) % len(playlist)
                pygame.mixer.music.load(playlist[current_track_index])
                pygame.mixer.music.play()
                is_playing = True

  

    draw_text("Music Player", font_title, BLUE, 20, 20)

    
    draw_text("Управление (нажимайте на клавиатуре):", font_text, GRAY, 20, 80)
    draw_text("[P] - Play / Pause", font_text, BLACK, 40, 110)
    draw_text("[S] - Stop", font_text, BLACK, 40, 140)
    draw_text("[N] - Next track", font_text, BLACK, 40, 170)
    draw_text("[B] - Previous track", font_text, BLACK, 40, 200)
    draw_text("[Q] - Quit", font_text, BLACK, 40, 230)

    
    track_name = os.path.basename(playlist[current_track_index])
    draw_text("Текущий трек:", font_text, GRAY, 20, 280)
    draw_text(f"{current_track_index + 1}/{len(playlist)}: {track_name}", font_title, BLACK, 20, 310)

   
    status_text = "Воспроизведение..." if is_playing else "Пауза / Стоп"
    status_color = (0, 153, 0) if is_playing else (204, 0, 0)  
    draw_text(status_text, font_text, status_color, 20, 350)

    
    pygame.display.flip()


pygame.mixer.quit()
pygame.quit()
