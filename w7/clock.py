import pygame
import datetime
import sys


pygame.init()

WIDTH, HEIGHT = 1400, 1050
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mickey Mouse Clock")
clock = pygame.time.Clock()


CENTER = (WIDTH // 2, HEIGHT // 2)


def load_image(path):
    try:
        
        return pygame.image.load(path).convert_alpha()
    except pygame.error:
        print(f"Ошибка: Не удалось найти файл {path}. Проверьте папку images!")
        sys.exit()



face = load_image("images/face.png")
hand_right = load_image("images/right.png")  
hand_left = load_image("images/left.png")  


def rotate_hand(image, angle):
    """Функция для вращения руки вокруг центра"""
    
    rotated_image = pygame.transform.rotate(image, -angle)
   
    new_rect = rotated_image.get_rect(center=CENTER)
    return rotated_image, new_rect


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    now = datetime.datetime.now()
    seconds = now.second
    minutes = now.minute

    offset_right = 0  
    offset_left = 0  
    
    angle_sec = (seconds * 6) - offset_left
    angle_min = (minutes * 6) - offset_right
   
    screen.fill((255, 255, 255))  

   
    screen.blit(face, (0, 0))

   
    img_min, rect_min = rotate_hand(hand_right, angle_sec)
    screen.blit(img_min, rect_min)

   
    img_sec, rect_sec = rotate_hand(hand_left, angle_min)
    screen.blit(img_sec, rect_sec)


    pygame.display.flip()
    clock.tick(60)  

pygame.quit()
