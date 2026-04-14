import pygame
import os
import sys

# Инициализация Pygame и модуля микшера (для звука)
pygame.init()
pygame.mixer.init()

# Настройки окна
WIDTH, HEIGHT = 1000, 1000
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Music Player")

# Настройки шрифтов
font_title = pygame.font.SysFont("Arial", 36, bold=True)
font_text = pygame.font.SysFont("Arial", 24)

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 102, 204)
GRAY = (200, 200, 200)

# 1. Загрузка плейлиста
music_folder = "music"  # Папка с музыкой должна лежать рядом с этим файлом
playlist = []

# Автоматически ищем все mp3 и wav файлы в папке music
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

# Переменные состояния плеера
current_track_index = 0
is_playing = False


# Функция для вывода текста на экран
def draw_text(text, font, color, x, y):
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))


# Главный цикл
running = True
while running:
    # Заливаем фон
    screen.fill(WHITE)

    # Обработка событий (нажатия клавиш)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            # Q = Quit (Выход)
            if event.key == pygame.K_q:
                running = False

            # P = Play (Играть / Пауза)
            elif event.key == pygame.K_p:
                if not is_playing:
                    # Если музыка вообще не загружена, загружаем текущий трек
                    if not pygame.mixer.music.get_busy():
                        pygame.mixer.music.load(playlist[current_track_index])
                        pygame.mixer.music.play()
                    else:
                        pygame.mixer.music.unpause()  # Снимаем с паузы
                    is_playing = True
                else:
                    pygame.mixer.music.pause()  # Ставим на паузу
                    is_playing = False

            # S = Stop (Стоп)
            elif event.key == pygame.K_s:
                pygame.mixer.music.stop()
                is_playing = False

            # N = Next track (Следующий)
            elif event.key == pygame.K_n:
                # Переключаем индекс на 1 вперед. Если конец списка - идем в начало
                current_track_index = (current_track_index + 1) % len(playlist)
                pygame.mixer.music.load(playlist[current_track_index])
                pygame.mixer.music.play()
                is_playing = True

            # B = Previous track (Предыдущий / Назад)
            elif event.key == pygame.K_b:
                # Переключаем индекс на 1 назад. Если начало списка - идем в конец
                current_track_index = (current_track_index - 1) % len(playlist)
                pygame.mixer.music.load(playlist[current_track_index])
                pygame.mixer.music.play()
                is_playing = True

    # --- ОТРИСОВКА ИНТЕРФЕЙСА ---

    # 1. Заголовок
    draw_text("Music Player", font_title, BLUE, 20, 20)

    # 2. Инструкция по управлению
    draw_text("Управление (нажимайте на клавиатуре):", font_text, GRAY, 20, 80)
    draw_text("[P] - Play / Pause", font_text, BLACK, 40, 110)
    draw_text("[S] - Stop", font_text, BLACK, 40, 140)
    draw_text("[N] - Next track", font_text, BLACK, 40, 170)
    draw_text("[B] - Previous track", font_text, BLACK, 40, 200)
    draw_text("[Q] - Quit", font_text, BLACK, 40, 230)

    # 3. Информация о текущем треке
    # Вытаскиваем только имя файла из полного пути (чтобы не писать music/song.mp3)
    track_name = os.path.basename(playlist[current_track_index])
    draw_text("Текущий трек:", font_text, GRAY, 20, 280)
    draw_text(f"{current_track_index + 1}/{len(playlist)}: {track_name}", font_title, BLACK, 20, 310)

    # 4. Статус воспроизведения
    status_text = "Воспроизведение..." if is_playing else "Пауза / Стоп"
    status_color = (0, 153, 0) if is_playing else (204, 0, 0)  # Зеленый если играет, красный если стоит
    draw_text(status_text, font_text, status_color, 20, 350)

    # Обновляем экран
    pygame.display.flip()

# Выход
pygame.mixer.quit()
pygame.quit()