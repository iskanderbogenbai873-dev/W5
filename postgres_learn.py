import pygame
import datetime
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions and FPS
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 800
FPS = 1

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Set up the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Mickey Mouse Clock")
clock = pygame.time.Clock()

# Load and prepare images
# (Assume original hand graphic is pointing UP for 0 degrees)
try:
    mickey_hand_orig = pygame.image.load("mickeyclock.jpeg")

    # Scale hands for minute and second. Minute is longer and thicker.
    hand_min_scaled = pygame.transform.scale(mickey_hand_orig, (10, 200))  # Minute
    hand_sec_scaled = pygame.transform.scale(mickey_hand_orig, (5, 150))  # Second
except FileNotFoundError:
    print("Error: images/mickey_hand.png not found. Please add it to the images folder.")
    sys.exit()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Clear screen with white background
    screen.fill(WHITE)

    # Get current time
    now = datetime.datetime.now()
    minutes = now.minute
    seconds = now.second

    # Calculate angles based on current time
    # 360 degrees / 60 units = 6 degrees per unit (negative for clockwise rotation in Pygame)
    angle_min = -(minutes * 6)
    angle_sec = -(seconds * 6)

    # Draw Clock Face (simple circle)
    pygame.draw.circle(screen, BLACK, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2), 250, 5)

    # Draw Minute Hand
    rotated_min = pygame.transform.rotate(hand_min_scaled, angle_min)
    rect_min = rotated_min.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    screen.blit(rotated_min, rect_min)

    # Draw Second Hand
    rotated_sec = pygame.transform.rotate(hand_sec_scaled, angle_sec)
    rect_sec = rotated_sec.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    screen.blit(rotated_sec, rect_sec)

    # Update Display
    pygame.display.flip()

    # Process updates once per second
    clock.tick(FPS)