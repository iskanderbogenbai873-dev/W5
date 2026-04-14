import pygame
import datetime
import sys

# Инициализация
pygame.init()

# Настройки окна (если циферблат больше или меньше, поменяйте эти цифры)
WIDTH, HEIGHT = 1400, 1050
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mickey Mouse Clock")
clock = pygame.time.Clock()

# Центр экрана
CENTER = (WIDTH // 2, HEIGHT // 2)


def load_image(path):
    try:
        # convert_alpha() сохраняет прозрачность фона
        return pygame.image.load(path).convert_alpha()
    except pygame.error:
        print(f"Ошибка: Не удалось найти файл {path}. Проверьте папку images!")
        sys.exit()


# Загружаем ваши картинки
face = load_image("images/face.png")
hand_right = load_image("images/right.png")  # Минуты (правая рука)
hand_left = load_image("images/left.png")  # Секунды (левая рука)


def rotate_hand(image, angle):
    """Функция для вращения руки вокруг центра"""
    # В Pygame минус крутит по часовой стрелке
    rotated_image = pygame.transform.rotate(image, -angle)
    # Пересчитываем рамку (rect), чтобы центр вращения не смещался
    new_rect = rotated_image.get_rect(center=CENTER)
    return rotated_image, new_rect


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. Получаем текущее время
    now = datetime.datetime.now()
    seconds = now.second
    minutes = now.minute

    # 2. Высчитываем угол (6 градусов на 1 секунду/минуту)
    # --- НАСТРОЙКА СМЕЩЕНИЯ ---
    # Если рука спешит или отстает, меняйте эти цифры (от 0 до 360)
    # пока время не совпадет с настоящим.
    offset_right = 0  # Поправка для правой руки
    offset_left = 0  # Поправка для левой руки

    # Высчитываем угол с учетом поправки
    angle_sec = (seconds * 6) - offset_left
    angle_min = (minutes * 6) - offset_right
    # 3. Отрисовка
    screen.fill((255, 255, 255))  # Заливаем фон белым

    # Сначала рисуем тело (циферблат) в самом низу
    screen.blit(face, (0, 0))

    # Затем вращаем и рисуем минутную руку
    img_min, rect_min = rotate_hand(hand_right, angle_sec)
    screen.blit(img_min, rect_min)

    # Затем вращаем и рисуем секундную руку (она будет поверх минутной)
    img_sec, rect_sec = rotate_hand(hand_left, angle_min)
    screen.blit(img_sec, rect_sec)

    # Обновляем экран
    pygame.display.flip()
    clock.tick(60)  # 60 кадров в секунду для плавности

pygame.quit()