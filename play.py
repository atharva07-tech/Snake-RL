
import pygame
import pickle

from environment import SnakeGame
from agent import QLearningAgent


# Initialize Pygame
pygame.init()

# Create game environment
game = SnakeGame()

# Create AI agent
agent = QLearningAgent(epsilon=0)

# Load the trained Q-table
with open("q_table.pkl", "rb") as file:
    agent.q_table = pickle.load(file)


# Screen settings
WIDTH = game.width
HEIGHT = game.height
CELL_SIZE = game.cell_size

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake AI - Q Learning")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)


# Colors
BLACK = (20, 20, 20)
GREEN = (0, 200, 80)
RED = (230, 50, 50)
WHITE = (255, 255, 255)


# Start a game
state = game.reset()
running = True


while running:

    # Handle window events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # AI chooses an action
    action = agent.get_action(state)

    # Environment executes the action
    next_state, reward, done = game.step(action)

    # Update current state
    state = next_state

    # Clear screen
    screen.fill(BLACK)

    # Draw snake
    for x, y in game.snake:

        pygame.draw.rect(
            screen,
            GREEN,
            (x * CELL_SIZE, y * CELL_SIZE,
             CELL_SIZE, CELL_SIZE)
        )

    # Draw food
    if game.food is not None:

        x, y = game.food

        pygame.draw.rect(
            screen,
            RED,
            (x * CELL_SIZE, y * CELL_SIZE,
             CELL_SIZE, CELL_SIZE)
        )

    # Display score
    score_text = font.render(
        f"Score: {game.score}",
        True,
        WHITE
    )

    screen.blit(score_text, (10, 10))

    # Display everything
    pygame.display.update()

    # If game is over
    if done:

        game_over_text = font.render(
            "Game Over!",
            True,
            WHITE
        )

        screen.blit(
            game_over_text,
            (WIDTH // 2 - 70, HEIGHT // 2)
        )

        pygame.display.update()

        pygame.time.wait(1500)

        # Start another game
        state = game.reset()

    # Control game speed
    clock.tick(20)


pygame.quit()
