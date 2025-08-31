import pygame
import random
from pygame.locals import *

SIZE = 30
WIDTH = 1000
HEIGHT = 600

class Apple:
    def __init__(self, parent_screen):
        self.parent_screen = parent_screen
        self.apple_image = pygame.image.load("assets/apple.png")
        self.apple_image_scaled = pygame.transform.scale(self.apple_image, (25, 30))
        self.x = SIZE * 3
        self.y = SIZE * 3

    def draw(self):
        self.parent_screen.blit(self.apple_image_scaled, (self.x, self.y))

    def move(self):
        self.x = random.randint(0, (WIDTH - SIZE) // SIZE) * SIZE
        self.y = random.randint(0, (HEIGHT - SIZE) // SIZE) * SIZE

class Snake:
    def __init__(self, parent_screen, length):
        self.length = length
        self.parent_screen = parent_screen
        self.block = pygame.image.load("assets/block.png")
        self.block_scaled = pygame.transform.scale(self.block, (SIZE, SIZE))
        self.x = [SIZE] * length
        self.y = [SIZE] * length
        self.direction = 'RIGHT'

    def walk(self):
        for i in range(self.length - 1, 0, -1):
            self.x[i] = self.x[i - 1]
            self.y[i] = self.y[i - 1]

        if self.direction == 'UP':
            self.y[0] -= SIZE
        elif self.direction == 'DOWN':
            self.y[0] += SIZE
        elif self.direction == 'LEFT':
            self.x[0] -= SIZE
        elif self.direction == 'RIGHT':
            self.x[0] += SIZE

        self.draw()

    def move_up(self):
        if self.direction != 'DOWN':
            self.direction = 'UP'

    def move_down(self):
        if self.direction != 'UP':
            self.direction = 'DOWN'

    def move_left(self):
        if self.direction != 'RIGHT':
            self.direction = 'LEFT'

    def move_right(self):
        if self.direction != 'LEFT':
            self.direction = 'RIGHT'

    def increase_length(self):
        self.length += 1
        self.x.append(self.x[-1])
        self.y.append(self.y[-1])

    def draw(self):
        for i in range(self.length):
            self.parent_screen.blit(self.block_scaled, (self.x[i], self.y[i]))

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.snake = Snake(self.screen, 3)
        self.apple = Apple(self.screen)

    def is_collision(self, x1, y1, x2, y2):
        return x1 == x2 and y1 == y2

    def render_bg(self):
        bg = pygame.image.load("assets/snake_bg.png")
        bg_scaled = pygame.transform.scale(bg, (WIDTH, HEIGHT))
        self.screen.blit(bg_scaled, (0, 0))
        
    def play(self):
        self.render_bg()
        self.snake.walk()
        self.apple.draw()
        self.display_score()
        pygame.display.flip()

        # Collision with apple
        if self.is_collision(self.snake.x[0], self.snake.y[0], self.apple.x, self.apple.y):
            self.snake.increase_length()
            self.apple.move()

        # Collision with itself
        for i in range(3, self.snake.length):
            if self.is_collision(self.snake.x[0], self.snake.y[0], self.snake.x[i], self.snake.y[i]):
                raise Exception("Collision occurred! Game Over!")

        # Collision with wall
        if (
            self.snake.x[0] < 0 or self.snake.x[0] >= WIDTH or
            self.snake.y[0] < 0 or self.snake.y[0] >= HEIGHT
        ):
            raise Exception("Hit the wall! Game Over!")

    def display_score(self):
        font = pygame.font.SysFont('arial', 30)
        score = font.render(f'Score: {self.snake.length - 2}', True, (255, 255, 255))
        self.screen.blit(score, (10, 10))

    def show_game_over(self):
        self.render_bg()
        font = pygame.font.SysFont('arial', 30)
        game_over_text = font.render(f"Game Over! Your score is {self.snake.length - 2}", True, (255, 255, 255))
        self.screen.blit(game_over_text, (300, 250))
        button_txt = font.render("Press Enter to play again or Escape to exit", True, (255, 255, 255))
        self.screen.blit(button_txt, (200, 300))
        pygame.display.flip()


    def reset(self):
        self.snake = Snake(self.screen, 2)
        self.apple = Apple(self.screen)
        self.apple.move()
        
    def run(self):
        running = True
        pause = False
        clock = pygame.time.Clock()

        while running:
            for event in pygame.event.get():
                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        running = False
                    if event.key == K_RETURN:
                        pause = False
                        self.reset()
                    if not pause:
                        if event.key == K_UP:
                            self.snake.move_up()
                        elif event.key == K_DOWN:
                            self.snake.move_down()
                        elif event.key == K_LEFT:
                            self.snake.move_left()
                        elif event.key == K_RIGHT:
                            self.snake.move_right()

                elif event.type == QUIT:
                    running = False

            try:
                if not pause:
                    self.play()
            except Exception as e:
                self.show_game_over()
                pause = True
                self.reset()

            clock.tick(4) 

if __name__ == "__main__":
    Game().run()
