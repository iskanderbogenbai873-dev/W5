import pygame
import math
import sys
from datetime import datetime

# --- Инициализация ---
pygame.init()
WIDTH, HEIGHT = 520, 520
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mickey Mouse Clock")
clock = pygame.time.Clock()

# --- Цвета ---
BLACK = (10, 10, 10)
WHITE = (255, 255, 255)
RED = (210, 30, 30)
YELLOW = (255, 220, 50)
SKIN = (255, 213, 170)
DARK_SKIN = (230, 175, 120)
GLOVE_WHITE = (245, 245, 240)
GREY = (180, 180, 180)
DARK_GREY = (90, 90, 90)
BG_TOP = (20, 20, 35)
BG_BOT = (10, 10, 20)


# ──────────────────────────────────────────────
# УТИЛИТЫ
# ──────────────────────────────────────────────

def draw_gradient_bg(surface):
    """Вертикальный градиент фона."""
    for y in range(HEIGHT):
        t = y / HEIGHT
        r = int(BG_TOP[0] + (BG_BOT[0] - BG_TOP[0]) * t)
        g = int(BG_TOP[1] + (BG_BOT[1] - BG_TOP[1]) * t)
        b = int(BG_TOP[2] + (BG_BOT[2] - BG_TOP[2]) * t)
        pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))


def rotate_point(px, py, cx, cy, angle_deg):
    """Вращение точки (px,py) вокруг центра (cx,cy)."""
    rad = math.radians(angle_deg)
    dx, dy = px - cx, py - cy
    nx = dx * math.cos(rad) - dy * math.sin(rad) + cx
    ny = dx * math.sin(rad) + dy * math.cos(rad) + cy
    return nx, ny


def rotate_surf_around_pivot(surface, angle_deg, pivot_in_surf, dest_pos):
    """
    Вращает surface вокруг точки pivot_in_surf (относительно surface)
    и рисует его так, чтобы pivot оказался в dest_pos на экране.
    Возвращает (rotated_surface, rect).
    """
    rotated = pygame.transform.rotozoom(surface, -angle_deg, 1.0)
    # Пересчёт позиции pivot после вращения
    w, h = surface.get_size()
    rw, rh = rotated.get_size()
    # Pivot в системе координат поверхности (от центра)
    ox = pivot_in_surf[0] - w / 2
    oy = pivot_in_surf[1] - h / 2
    rad = math.radians(angle_deg)
    rx = ox * math.cos(rad) - oy * math.sin(rad)
    ry = ox * math.sin(rad) + oy * math.cos(rad)
    # Topleft rotated surface
    topleft = (dest_pos[0] - rw / 2 - rx,
               dest_pos[1] - rh / 2 - ry)
    rect = rotated.get_rect(topleft=topleft)
    return rotated, rect


# ──────────────────────────────────────────────
# РИСОВАНИЕ РУКАВИЦЫ МИККИ
# ──────────────────────────────────────────────

def build_glove_surface(pointing_up=True):
    """
    Создаёт Surface с рукавицей.
    Рука «указывает вверх» — это позиция 12 часов (минутная стрелка).
    pointing_up=False для секундной (зеркальная).
    Возвращает (surface, pivot_y) — y-координата точки запястья.
    """
    W, H = 90, 160
    surf = pygame.Surface((W, H), pygame.SRCALPHA)

    # === РУКАВИЦА ===
    # Ладонь — большой белый овал
    palm_cx, palm_cy = W // 2, H - 55
    pygame.draw.ellipse(surf, GLOVE_WHITE, (palm_cx - 28, palm_cy - 32, 56, 64))

    # Четыре пальца (маленькие эллипсы сверху)
    finger_positions = [
        (palm_cx - 20, palm_cy - 44),
        (palm_cx - 7, palm_cy - 50),
        (palm_cx + 7, palm_cy - 48),
        (palm_cx + 20, palm_cy - 42),
    ]
    for fx, fy in finger_positions:
        pygame.draw.ellipse(surf, GLOVE_WHITE, (fx - 9, fy - 14, 18, 28))
        # Контур пальцев
        pygame.draw.ellipse(surf, DARK_GREY, (fx - 9, fy - 14, 18, 28), 1)

    # Большой палец — сбоку
    pygame.draw.ellipse(surf, GLOVE_WHITE, (palm_cx - 38, palm_cy - 18, 20, 30))
    pygame.draw.ellipse(surf, DARK_GREY, (palm_cx - 38, palm_cy - 18, 20, 30), 1)

    # Контур ладони
    pygame.draw.ellipse(surf, DARK_GREY, (palm_cx - 28, palm_cy - 32, 56, 64), 2)

    # Линии на ладони (складки перчатки)
    for i, (fx, fy) in enumerate(finger_positions):
        pygame.draw.line(surf, DARK_GREY,
                         (fx, palm_cy - 32), (fx, fy - 14), 1)

    # === МАНЖЕТ ===
    cuff_y = H - 28
    pygame.draw.ellipse(surf, RED, (palm_cx - 26, cuff_y - 14, 52, 28))
    pygame.draw.ellipse(surf, (160, 20, 20), (palm_cx - 26, cuff_y - 14, 52, 28), 2)
    # Полосы на манжете
    for dx in [-8, 0, 8]:
        pygame.draw.line(surf, (160, 20, 20),
                         (palm_cx + dx, cuff_y - 12),
                         (palm_cx + dx, cuff_y + 12), 1)

    # Точка запястья (pivot) — нижняя часть манжета
    pivot_y = H - 8

    if not pointing_up:
        # Зеркально по горизонтали для левой руки
        surf = pygame.transform.flip(surf, True, False)

    return surf, pivot_y


# ──────────────────────────────────────────────
# РИСОВАНИЕ ЦИФЕРБЛАТА
# ──────────────────────────────────────────────

def draw_clock_face(surface, cx, cy, radius):
    """Циферблат с лицом Микки."""

    # Внешний обод
    pygame.draw.circle(surface, (50, 50, 60), (cx, cy), radius + 8)
    pygame.draw.circle(surface, YELLOW, (cx, cy), radius + 8, 4)

    # Основной круг
    pygame.draw.circle(surface, (240, 235, 220), (cx, cy), radius)
    pygame.draw.circle(surface, BLACK, (cx, cy), radius, 3)

    # Ушки Микки
    for ear_dx in [-1, 1]:
        ex = cx + ear_dx * int(radius * 0.68)
        ey = cy - int(radius * 0.68)
        ear_r = int(radius * 0.38)
        pygame.draw.circle(surface, BLACK, (ex, ey), ear_r)
        pygame.draw.circle(surface, (40, 40, 40), (ex, ey), ear_r, 2)

    # Лицо Микки в центре (маленькое)
    face_r = int(radius * 0.30)
    pygame.draw.ellipse(surface, SKIN,
                        (cx - face_r, cy - face_r - 4, face_r * 2, face_r * 2 + 8))
    # Глаза
    for ex in [-1, 1]:
        eye_x = cx + ex * int(face_r * 0.4)
        eye_y = cy - int(face_r * 0.2)
        pygame.draw.ellipse(surface, BLACK,
                            (eye_x - 4, eye_y - 5, 8, 10))
        pygame.draw.circle(surface, WHITE,
                           (eye_x + 1, eye_y - 1), 2)
    # Нос
    pygame.draw.ellipse(surface, BLACK,
                        (cx - 5, cy + int(face_r * 0.1), 10, 7))
    # Рот
    pygame.draw.arc(surface, BLACK,
                    (cx - 10, cy + int(face_r * 0.2), 20, 14),
                    math.radians(200), math.radians(340), 2)
    # Щёчки
    for sx in [-1, 1]:
        pygame.draw.circle(surface, (255, 180, 150),
                           (cx + sx * int(face_r * 0.65),
                            cy + int(face_r * 0.25)), 5)

    # Деления минут/часов
    font_tick = pygame.font.SysFont("arial", 13, bold=True)
    for i in range(60):
        angle = math.radians(i * 6 - 90)
        if i % 5 == 0:
            # Часовые деления
            x1 = cx + (radius - 18) * math.cos(angle)
            y1 = cy + (radius - 18) * math.sin(angle)
            x2 = cx + (radius - 4) * math.cos(angle)
            y2 = cy + (radius - 4) * math.sin(angle)
            pygame.draw.line(surface, BLACK, (int(x1), int(y1)),
                             (int(x2), int(y2)), 3)
            # Цифры (только 12, 3, 6, 9)
            num = i // 5
            if num in (0, 3, 6, 9):
                label = "12" if num == 0 else str(num)
                tx = cx + (radius - 32) * math.cos(angle)
                ty = cy + (radius - 32) * math.sin(angle)
                txt = font_tick.render(label, True, BLACK)
                surface.blit(txt, txt.get_rect(center=(int(tx), int(ty))))
        else:
            # Минутные деления
            x1 = cx + (radius - 10) * math.cos(angle)
            y1 = cy + (radius - 10) * math.sin(angle)
            x2 = cx + (radius - 4) * math.cos(angle)
            y2 = cy + (radius - 4) * math.sin(angle)
            pygame.draw.line(surface, DARK_GREY,
                             (int(x1), int(y1)), (int(x2), int(y2)), 1)


# ──────────────────────────────────────────────
# РИСОВАНИЕ СТРЕЛКИ-РУКАВИЦЫ
# ──────────────────────────────────────────────

def draw_hand(surface, glove_surf, pivot_y_in_surf, cx, cy, angle_deg):
    """
    Рисует руку-стрелку.
    angle_deg=0  → рука смотрит вверх (12 часов).
    """
    rotated, rect = rotate_surf_around_pivot(
        glove_surf,
        angle_deg,
        (glove_surf.get_width() // 2, pivot_y_in_surf),
        (cx, cy)
    )
    surface.blit(rotated, rect.topleft)


# ──────────────────────────────────────────────
# ГЛАВНЫЙ ЦИКЛ
# ──────────────────────────────────────────────

def main():
    cx, cy = WIDTH // 2, HEIGHT // 2
    radius = 195

    glove_min, pivot_min = build_glove_surface(pointing_up=True)  # Минутная
    glove_sec, pivot_sec = build_glove_surface(pointing_up=False)  # Секундная

    font_time = pygame.font.SysFont("couriernew", 22, bold=True)

    # Кэш циферблата (статичная часть)
    face_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

        now = datetime.now()
        minutes = now.minute
        seconds = now.second

        # Углы: 0° = 12 часов, по часовой стрелке
        # Минутная: 360° / 60 мин = 6° на минуту
        min_angle = minutes * 6 + seconds * 0.1  # плавное движение
        # Секундная: 6° на секунду
        sec_angle = seconds * 6

        # --- Фон ---
        draw_gradient_bg(screen)

        # --- Звёздочки декоративные ---
        for sx, sy, sr in [(60, 80, 2), (440, 100, 1.5), (80, 400, 1.5),
                           (460, 380, 2), (200, 60, 1), (350, 450, 1)]:
            pygame.draw.circle(screen, (200, 200, 255), (sx, sy), int(sr))

        # --- Тень под часами ---
        pygame.draw.ellipse(screen, (5, 5, 15),
                            (cx - radius - 10, cy - radius - 10,
                             (radius + 10) * 2, (radius + 10) * 2))

        # --- Циферблат ---
        draw_clock_face(screen, cx, cy, radius)

        # --- Стрелки ---
        # Секундная (левая рука) — рисуем ПЕРВОЙ (снизу)
        draw_hand(screen, glove_sec, pivot_sec, cx, cy, sec_angle)
        # Минутная (правая рука) — рисуем поверх
        draw_hand(screen, glove_min, pivot_min, cx, cy, min_angle)

        # --- Центральная ось ---
        pygame.draw.circle(screen, BLACK, (cx, cy), 10)
        pygame.draw.circle(screen, YELLOW, (cx, cy), 6)
        pygame.draw.circle(screen, BLACK, (cx, cy), 6, 1)

        # --- Цифровое время (MM:SS) ---
        time_str = f"{minutes:02d}:{seconds:02d}"
        time_surf = font_time.render(time_str, True, YELLOW)
        time_bg = pygame.Surface((time_surf.get_width() + 16,
                                  time_surf.get_height() + 8), pygame.SRCALPHA)
        time_bg.fill((0, 0, 0, 160))
        pygame.draw.rect(time_bg, YELLOW,
                         (0, 0, *time_bg.get_size()), 1, border_radius=4)
        tx = cx - time_bg.get_width() // 2
        ty = cy + radius - 50
        screen.blit(time_bg, (tx, ty))
        screen.blit(time_surf, (tx + 8, ty + 4))

        # --- Подпись ---
        font_sub = pygame.font.SysFont("georgia", 14, italic=True)
        sub = font_sub.render("Mickey Mouse Clock  ·  ESC to quit", True, GREY)
        screen.blit(sub, sub.get_rect(centerx=cx, bottom=HEIGHT - 12))

        pygame.display.flip()
        clock.tick(30)  # 30 FPS достаточно для плавности


if __name__ == "__main__":
    main()
