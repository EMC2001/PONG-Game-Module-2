import pygame

pygame.init()

WIDTH, HEIGHT = 1000, 600
wn = pygame.display.set_mode((WIDTH, HEIGHT))   
pygame.display.set_caption("Pong Game")
run = True
game_over = False

player_1 = player_2 =0

#colors
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

winning_font = pygame.font.SysFont("comicsans", 100)

#ball
radius = 15
ball_x, ball_y = WIDTH/2 - radius, HEIGHT/2 - radius
ball_vel_x, ball_vel_y = 0.8, 0.8

#paddles
paddle_width, paddle_height = 20, 120
left_paddle_y =  right_paddle_y = HEIGHT/2 - paddle_height/2
left_paddle_x, right_paddle_x = 100 - paddle_width/2, WIDTH -(100 - paddle_width/2)
right_paddle_vel = left_paddle_vel = 0

while run:
    wn.fill(BLACK)
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False
        elif i.type == pygame.KEYDOWN:
            if i.key == pygame.K_UP:
                right_paddle_vel = -0.9
            if i.key == pygame.K_DOWN:
                right_paddle_vel = 0.9
            if i.key == pygame.K_w:
                left_paddle_vel = -0.9
            if i.key == pygame.K_s:
                left_paddle_vel = 0.9

        elif i.type == pygame.KEYUP:
            right_paddle_vel = 0
            left_paddle_vel = 0

    #ball movement
    if ball_y <= 0 + radius or ball_y >= HEIGHT - radius:
        ball_vel_y *= -1
    if ball_x >= WIDTH - radius:
        player_1 += 1
        ball_x, ball_y = WIDTH/2 - radius, HEIGHT/2 - radius
        ball_vel_x *= -1
        ball_vel_y *= -1

    if ball_x <= 0 + radius:
        player_2 += 1
        ball_x, ball_y = WIDTH/2 - radius, HEIGHT/2 - radius
        ball_vel_x, ball_vel_y = 0.8, 0.8

    #paddle movements
    if left_paddle_y >= HEIGHT - paddle_height:
        left_paddle_y = HEIGHT - paddle_height
    if left_paddle_y <= 0:
        left_paddle_y = 0
    if right_paddle_y >= HEIGHT - paddle_height:
        right_paddle_y = HEIGHT - paddle_height
    if right_paddle_y <= 0:
        right_paddle_y = 0


    #collisions
    if left_paddle_x <= ball_x <= left_paddle_x + paddle_width:
        if left_paddle_y <= ball_y <= left_paddle_y + paddle_height:
            ball_x = left_paddle_x + paddle_width
            ball_vel_x *= -1

    if right_paddle_x <= ball_x <= right_paddle_x + paddle_width:
        if right_paddle_y <= ball_y <= right_paddle_y + paddle_height:
            ball_x = right_paddle_x
            ball_vel_x *= -1
    #movements
    if not game_over:
        ball_x += ball_vel_x
        ball_y += ball_vel_y
        right_paddle_y += right_paddle_vel
        left_paddle_y += left_paddle_vel

    #Scoreboard
    font = pygame.font.SysFont("comicsans", 32)
    score = font.render("Player 1:" + str(player_1), True, WHITE)
    wn.blit(score, (25, 25))
    score = font.render("Player 2:" + str(player_2), True, WHITE)
    wn.blit(score, (825, 25))

    #Game Over
    if player_1 >= 3:
        game_over = True
        winner = "Player 1 Wins!"

    if player_2 >= 3:
        game_over = True
        winner = "Player 2 Wins!"

    if not game_over:
        pygame.draw.circle(wn, BLUE, (ball_x, ball_y), radius)
        pygame.draw.rect(wn, RED, pygame.Rect(left_paddle_x, left_paddle_y, paddle_width, paddle_height))
        pygame.draw.rect(wn, RED, pygame.Rect(right_paddle_x, right_paddle_y, paddle_width, paddle_height))
    else:
        wn.fill(BLACK)
        endscreen = winning_font.render(winner, True, WHITE)
        wn.blit(endscreen, (200, 250))
    
    pygame.display.update()