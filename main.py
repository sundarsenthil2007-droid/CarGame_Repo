import pygame
import random

# 1. INITIALIZE PYGAME
pygame.init()
WIDTH, HEIGHT = 500, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sundar's Bullet 350 Highway Rider")
clock = pygame.time.Clock()

# 2. LOAD IMAGES (Assets)
# Make sure "rider.png" is in the same folder as this script!
try:
    player_img = pygame.image.load("rider.png").convert_alpha()
    player_img = pygame.transform.scale(player_img, (80, 140)) # Scale for better visibility
    
    # Using a rectangle for traffic if you don't have traffic.png yet
    enemy_img = pygame.Surface((70, 120))
    enemy_img.fill((200, 0, 0)) # Red car
except:
    print("Error: Could not find 'rider.png'. Make sure to save the image in this folder!")
    pygame.quit()
    exit()

# 3. GAME VARIABLES
player_x = WIDTH // 2 - 40
player_y = HEIGHT - 180
player_speed = 8

enemy_x = random.randint(100, WIDTH - 150)
enemy_y = -150
enemy_speed = 7

score = 0
road_y = 0 # For the scrolling road effect
font = pygame.font.SysFont("Arial", 30, bold=True)

# 4. THE MAIN GAME LOOP
running = True
while running:
    # --- A. Background & Road Effect ---
    screen.fill((50, 50, 50)) # Gray Road
    
    # Drawing scrolling road lines
    road_y += enemy_speed
    if road_y > 40:
        road_y = 0
    
    for i in range(-40, HEIGHT, 80):
        pygame.draw.rect(screen, (255, 255, 255), (WIDTH//2 - 5, i + road_y, 10, 40))

    # --- B. Event Handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- C. Movement Logic ---
    keys = pygame.key.get_pressed()
    if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and player_x > 50:
        player_x -= player_speed
    if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and player_x < WIDTH - 130:
        player_x += player_speed

    # Enemy Logic
    enemy_y += enemy_speed
    if enemy_y > HEIGHT:
        enemy_y = -150
        enemy_x = random.randint(100, WIDTH - 150)
        score += 1
        enemy_speed += 0.1 # Gradually get faster

    # --- D. Collision Detection ---
    player_rect = pygame.Rect(player_x, player_y, 70, 130)
    enemy_rect = pygame.Rect(enemy_x, enemy_y, 70, 120)

    if player_rect.colliderect(enemy_rect):
        print(f"CRASH! Final Score: {score}")
        running = False

    # --- E. Drawing Everything ---
    screen.blit(player_img, (player_x, player_y)) # Draw the Rider
    screen.blit(enemy_img, (enemy_x, enemy_y))    # Draw the Traffic

    # Display Score
    score_surf = font.render(f"Score: {score}", True, (255, 255, 0))
    screen.blit(score_surf, (20, 20))

    pygame.display.flip() # Refresh screen
    clock.tick(60)        # 60 Frames Per Second

# 5. QUIT
pygame.quit()