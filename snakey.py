import pygame
import random
import sys

print("Start and move with w-a-s-d keys.") 
pygame.init()

#screen variables:
screen_width = 600
screen_height = 600
map_size = 16

#snake variables:
body_width = screen_width / map_size
body_heigth = screen_height / map_size

screen = pygame.display.set_mode((screen_width, screen_height))
clock= pygame.time.Clock()
font = pygame.font.SysFont("Comic Sans MS", 74)

black = (0,0,0)
white = (255,255,255)

class Coordinates:
    def __init__(self, x=0, y=0, direction=' '):
        self.x = x
        self.y = y
        self.direction = direction
    
class Snake():
    def __init__(self):
        self.body = [Coordinates() for _ in range(map_size * map_size)]
        self.snake_size = 6

    def drawing_head(color, x_pos, y_pos, direction):
        
        if direction == 'up':
            pygame.draw.circle(screen, color, (x_pos + body_width / 2, y_pos + body_heigth / 2), body_width / 2)
            pygame.draw.rect (screen , color, (x_pos, y_pos + body_heigth / 2, body_width , body_heigth / 2))
        
        if direction == 'down':
            pygame.draw.circle(screen, color, (x_pos + body_width / 2, y_pos + body_heigth / 2), body_width / 2)
            pygame.draw.rect (screen , color, (x_pos, y_pos, body_width , body_heigth / 2))
        
        if direction == 'right':
            pygame.draw.circle(screen, color, (x_pos + body_width / 2, y_pos + body_heigth / 2), body_width / 2)
            pygame.draw.rect (screen , color, (x_pos, y_pos, body_width / 2, body_heigth))

        if direction == 'left':
            pygame.draw.circle(screen, color, (x_pos + body_width / 2, y_pos + body_heigth / 2), body_width / 2)
            pygame.draw.rect (screen , color, (x_pos + body_width / 2, y_pos, body_width / 2, body_heigth))

    def drawing_normal_tail(color, x_pos, y_pos):
        pygame.draw.rect (screen , color, (x_pos + body_width / 4 , y_pos, body_width / 2, body_heigth))
        pygame.draw.rect (screen , color, (x_pos, y_pos + body_heigth / 4, body_width, body_heigth / 2))
        pygame.draw.circle(screen, color, (x_pos + body_width / 4, y_pos + body_heigth / 4), body_width / 4)
        pygame.draw.circle(screen, color, (x_pos + 3 * body_width / 4, y_pos + body_heigth / 4), body_width / 4)
        pygame.draw.circle(screen, color, (x_pos + body_width / 4, y_pos + 3 * body_heigth / 4), body_width / 4)
        pygame.draw.circle(screen, color, (x_pos + 3 * body_width / 4, y_pos + 3 * body_heigth / 4), body_width / 4)
    
    def following(self):
        
        for motherfuckers in range(self.snake_size - 1, 0, -1):
            self.body[motherfuckers].x = self.body[motherfuckers - 1].x
            self.body[motherfuckers].y = self.body[motherfuckers - 1].y
            self.body[motherfuckers].direction = self.body[motherfuckers - 1].direction
    
    def growing(self):
        
        self.snake_size += 1
        self.body[self.snake_size - 1].x = self.body[self.snake_size -2].x
        self.body[self.snake_size - 1].y = self.body[self.snake_size -2].y
        self.body[self.snake_size - 1].direction = self.body[self.snake_size -2].direction  

while (1):

    #init the snake:
    snake = Snake()
    for anotherbigMF in range(snake.snake_size - 1):    
        snake.body[anotherbigMF].x = screen_width / 2 - body_width
        snake.body[anotherbigMF].y = screen_height / 2 - body_heigth
    game_over = False
    running = True
    moves = 0
    there_is_skibidi = False
    skibidi_cords = [2]
    score = 0

    def generating_random_cords():

        cords = []

        for x_skibidi in range(map_size):
            for y_skibidi in range(map_size):

                valid_position = True
                for i in range(snake.snake_size):
                    if snake.body[i].x == x_skibidi * body_width and snake.body[i].y == y_skibidi * body_heigth:
                        valid_position = False
                        break
                
                if valid_position:
                    cords.append([x_skibidi * body_width, y_skibidi * body_heigth])
        skibiditoilet = 0

        while True:
            
            skibiditoilet = random.randint(0, len(cords)) - 1
            if 0 < skibiditoilet <= len(cords) - 1 :
                return cords[skibiditoilet]

    def drawing_the_skibidi():
        global skibidi_cords
        global there_is_skibidi
        global score
    
        if snake.body[0].x == skibidi_cords[0] and snake.body[0].y == skibidi_cords[1]:  
            snake.growing()
            there_is_skibidi = False
            score += 1

        if not there_is_skibidi:
            skibidi_cords = generating_random_cords()
            there_is_skibidi = True
        
        pygame.draw.circle(screen, (250, 0, 0), (skibidi_cords[0] + body_width / 2, skibidi_cords[1] + body_heigth / 2), body_width / 2)

    def teleporting_boundary():

        if snake.body[0].x > screen_width - body_width:
            snake.body[0].x = 0
        if snake.body[0].x < 0:
            snake.body[0].x = screen_width - body_width
        if snake.body[0].y > screen_height - body_heigth:
            snake.body[0].y = 0
        if snake.body[0].y < 0:
            snake.body[0].y = screen_height - body_heigth

    def displaying_snake():

        Snake.drawing_normal_tail((0, 10, 10), snake.body[0].x, snake.body[0].y)   
        Snake.drawing_head((255, 60, 10),snake.body[0].x, snake.body[0].y, snake.body[0].direction)
        
        for anotherbigMF in range(snake.snake_size - 1):    
            Snake.drawing_normal_tail((255, 60, 30), snake.body[anotherbigMF + 1].x, snake.body[anotherbigMF + 1].y)

    def fade_to_black(screen, text):
        
        pygame.time.delay(300)
        fade_surface = pygame.Surface((screen_width, screen_height))
        
        fade_surface.fill(black)
        alpha = 0
        while alpha < 80:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            fade_surface.set_alpha(alpha)
            screen.blit(fade_surface, (0, 0))
            
            # Render the text
            if alpha > 30:
                text_surface = font.render(text, True, white)
                text_rect = text_surface.get_rect(center=(screen_width / 2, screen_height / 2))
                screen.blit(text_surface, text_rect)

            pygame.display.update()
            pygame.time.delay(15)
            alpha += 0.6

    def losing_to_self_collision ():
            global game_over

            for thisistherealMF in range( snake.snake_size - 1):
                if snake.body[0].x == snake.body[thisistherealMF + 1].x:
                    if snake.body[0].y == snake.body[thisistherealMF + 1].y:
                        game_over = True
                        print("hit")
                        
    #main loop:
    while running:
        
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                
                running = False
                pygame.quit()
                sys.exit()

        if not (game_over):
            snake.following()

            keys = pygame.key.get_pressed()
            
            if keys[pygame.K_w] and not(snake.body[0].direction == 'down') and not(snake.body[0].direction == 'up'):
                snake.body[0].y -= body_heigth
                snake.body[0].direction = 'up'

            elif keys[pygame.K_s] and not(snake.body[0].direction == 'up') and not(snake.body[0].direction == 'down'):
                snake.body[0].y += body_heigth
                snake.body[0].direction = 'down'

            elif keys[pygame.K_a] and not(snake.body[0].direction == 'right') and not(snake.body[0].direction == 'left'):
                snake.body[0].x -= body_width
                snake.body[0].direction = 'left'

            elif keys[pygame.K_d] and not(snake.body[0].direction == 'left') and not(snake.body[0].direction == 'right'):
                snake.body[0].x += body_width
                snake.body[0].direction = 'right'
            
            else:

                if snake.body[0].direction == 'up':
                    snake.body[0].y -= body_heigth

                elif snake.body[0].direction == 'down':
                    snake.body[0].y += body_heigth

                elif snake.body[0].direction == 'left':
                    snake.body[0].x -= body_width

                elif snake.body[0].direction == 'right':
                    snake.body[0].x += body_width  

            teleporting_boundary()

            if moves != 0:    
                losing_to_self_collision()

            if not(game_over):
                
                screen.fill((0, 60, 0))
                text = f"score: {score}" 
                font = pygame.font.SysFont('Comic Sans MS',30)
                text_surface = font.render(text, True, white)
                text_rect = text_surface.get_rect(center=(screen_width - 88, 30))
                screen.blit(text_surface, text_rect)
                drawing_the_skibidi()
                displaying_snake()  
                pygame.display.update()

                if keys[pygame.K_a] or keys[pygame.K_d] or keys[pygame.K_s] or keys[pygame.K_s] or keys[pygame.K_w]:
                    moves += 1
            
            else:
                
                pygame.draw.rect (screen , (0, 60, 0), (snake.body[1].x , snake.body[1].y, body_width, body_heigth))
                Snake.drawing_normal_tail((0, 10, 10), snake.body[0].x, snake.body[0].y)
                Snake.drawing_normal_tail((0, 10, 10), snake.body[1].x, snake.body[1].y)
                Snake.drawing_head((200, 0, 0), snake.body[1].x, snake.body[1].y, snake.body[0].direction)
                pygame.display.update()
                fade_to_black(screen, 'you lost')
                running = 0
               
        clock.tick(5)