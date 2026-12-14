import pygame
pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((400, 400))
x, y = 200, 200
running = True
started = False
score = 0
speed = 7
ghost_speed = .65
direction = "right"
ghost_x, ghost_y = 60, 60
font = pygame.font.SysFont(None, 36)
pellets = [
    (60, 60), (120, 60), (180, 60), (240, 60), (300, 60), (340, 60), 
    (60, 180), (340, 180),
    (60, 340), (120, 340), (180, 340), (240, 340), (300, 340), (340, 340)
]
walls = [
    pygame.Rect(0, 0, 400, 20),
    pygame.Rect(0, 380, 400, 20),
    pygame.Rect(0, 0, 20, 400),
    pygame.Rect(380, 0, 20, 400),
    pygame.Rect(100, 100, 200, 20),
    pygame.Rect(100, 280, 200, 20),
]
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    old_x = x
    if keys[pygame.K_LEFT]:
        x -= speed
        started = True
        direction = "left"
    if keys[pygame.K_RIGHT]:
        x += speed
        started = True
        direction = "right"
    player = pygame.Rect(x - 20, y - 20, 40, 40)
    for wall in walls:
        if player.colliderect(wall):
            x = old_x
    old_y = y
    if keys[pygame.K_UP]:
        y -= speed
        started = True
        direction = "up"
    if keys[pygame.K_DOWN]:
        y += speed
        started = True
        direction = "down"
    player = pygame.Rect(x - 20, y - 20, 40, 40)
    for wall in walls:
        if player.colliderect(wall):
            y = old_y                        
    for pellet in pellets[:]:
        if abs(x - pellet[0]) < 20 and abs(y - pellet[1]) < 20:
            pellets.remove(pellet)
            score += 10
            speed += 0.2
            ghost_speed += 0.03
        if len(pellets) == 0:
            print("YOU WIN!!! Score:", score)
            running = False    
        old_ghost_x = ghost_x
        if started and ghost_x < x:
            ghost_x += ghost_speed
        if started and ghost_x > x:
            ghost_x -= ghost_speed    
        ghost_rect = pygame.Rect(ghost_x - 20, ghost_y - 20, 40, 40)
        for wall in walls:
            if ghost_rect.colliderect(wall):
                ghost_x = old_ghost_x
        old_ghost_y = ghost_y
        if started and ghost_y < y:
            ghost_y += ghost_speed
        if started and ghost_y > y:
            ghost_y -= ghost_speed
        ghost_rect = pygame.Rect(ghost_x - 20, ghost_y - 20, 40, 40)
        for wall in walls:
            if ghost_rect.colliderect(wall):
                ghost_y = old_ghost_y    
        if abs(x - ghost_x) < 30 and abs(y - ghost_y) < 30:
            print ("GAME OVER!!! Score:", score)
            running = False
        screen.fill((0, 0, 0))
        for wall in walls:
            pygame.draw.rect(screen, (0, 0, 255), wall)
        for pellet in pellets:
            pygame.draw.circle(screen, (255, 255, 255), pellet, 5)
        text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(text, (30, 25))
        eye_dx = 0
        eye_dy = 0
        if x > ghost_x:
            eye_dx = 2
        if x < ghost_x:
            eye_dx = -2
        if y > ghost_y:
            eye_dy = 2
        if y < ghost_y:
            eye_dy = -2            
        pygame.draw.circle(screen, (255, 0, 0), (ghost_x, ghost_y), 20)        
        pygame.draw.circle(screen, (255, 255, 255), (ghost_x - 7, ghost_y - 5), 5)
        pygame.draw.circle(screen, (255, 255, 255), (ghost_x + 7, ghost_y - 5), 5)
        pygame.draw.circle(screen, (0, 0, 0), (ghost_x - 7 + eye_dx, ghost_y - 5 + eye_dy), 2)
        pygame.draw.circle(screen, (0, 0, 0), (ghost_x + 7 + eye_dy, ghost_y - 5 + eye_dy), 2)
        pygame.draw.circle(screen, (255, 255, 0), (x, y), 20)
        if direction == "right":
            pygame.draw.polygon(screen, (0, 0, 0), [(x, y), (x + 20, y - 10), (x + 20, y + 10)])
        if direction == "left":
            pygame.draw.polygon(screen, (0, 0, 0), [(x, y), (x - 20, y - 10), (x - 20, y + 10)])
        if direction == "up":
            pygame.draw.polygon(screen, (0, 0, 0), [(x, y), (x - 10, y - 20), (x + 10, y - 20)])
        if direction == "down":
            pygame.draw.polygon(screen, (0, 0, 0), [(x, y), (x - 10, y + 20), (x + 10, y + 20)])
        pygame.display.flip()
        clock.tick(60)

pygame.quit()             