
# ==========================================
# SNAKE GAME USING PYGAME
# Human-controlled version (Before RL)
# ==========================================

# Import required libraries
import pygame
import random


# ==========================================
# 1. INITIALIZE PYGAME
# ==========================================

pygame.init()


# ==========================================
# 2. GAME SETTINGS
# ==========================================

# Window dimensions
WIDTH = 600
HEIGHT = 600

# Size of each snake and food block
CELL_SIZE = 20

# Create the game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Set window title
pygame.display.set_caption("Snake Game - RL Project")

# Clock controls the game speed
clock = pygame.time.Clock()


# ==========================================
# 3. DEFINE COLORS
# ==========================================

BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)


# ==========================================
# 4. INITIALIZE THE SNAKE
# ==========================================

# Each tuple represents one body segment (x, y)
# First element is the snake's head

snake = [
    (300, 300),
    (280, 300),
    (260, 300)
]

# Initial direction is RIGHT
# (20, 0) means move 20 pixels horizontally

direction = (CELL_SIZE, 0)

# Stores the next direction based on keyboard input
next_direction = direction


# ==========================================
# 5. GENERATE FOOD
# ==========================================

def generate_food():

    # Find all grid positions that are not occupied
    # by the snake

    available_positions = [
        (x, y)
        for x in range(0, WIDTH, CELL_SIZE)
        for y in range(0, HEIGHT, CELL_SIZE)
        if (x, y) not in snake
    ]

    # If the snake fills the entire board
    if not available_positions:
        return None

    # Select one random available position
    return random.choice(available_positions)


# Generate the first food position
food = generate_food()


# ==========================================
# 6. SCORE AND GAME VARIABLES
# ==========================================

score = 0

# Controls whether the game is running
running = True

# Tracks whether the snake has died
game_over = False

# Font used to display the score
font = pygame.font.SysFont("Arial", 30)


# ==========================================
# 7. MAIN GAME LOOP
# ==========================================

# This loop runs continuously until the player
# closes the game window

while running:

    # --------------------------------------
    # A. HANDLE USER INPUT
    # --------------------------------------

    for event in pygame.event.get():

        # Check if the player closes the window
        if event.type == pygame.QUIT:
            running = False

        # Check keyboard input
        if event.type == pygame.KEYDOWN:

            # Move UP
            # Prevent moving directly backwards
            if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                next_direction = (0, -CELL_SIZE)

            # Move DOWN
            elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                next_direction = (0, CELL_SIZE)

            # Move LEFT
            elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                next_direction = (-CELL_SIZE, 0)

            # Move RIGHT
            elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                next_direction = (CELL_SIZE, 0)


    # --------------------------------------
    # B. UPDATE THE GAME
    # --------------------------------------

    if not game_over:

        # Apply the selected direction
        direction = next_direction

        # Get the current snake head
        head = snake[0]

        # Calculate the new head position
        new_head = (
            head[0] + direction[0],
            head[1] + direction[1]
        )

        # Check if the snake is going to eat food
        eating = new_head == food

        # ----------------------------------
        # CHECK WALL COLLISION
        # ----------------------------------

        wall_collision = (
            new_head[0] < 0 or
            new_head[0] >= WIDTH or
            new_head[1] < 0 or
            new_head[1] >= HEIGHT
        )

        # ----------------------------------
        # CHECK BODY COLLISION
        # ----------------------------------

        # Normally, the tail moves away during
        # the same update.

        # If food is eaten, the tail does not move.
        # Therefore, check the entire snake.

        if eating:
            body_to_check = snake
        else:
            body_to_check = snake[:-1]

        # Check whether the new head hits the body
        self_collision = new_head in body_to_check

        # ----------------------------------
        # HANDLE COLLISIONS
        # ----------------------------------

        if wall_collision or self_collision:

            # End the game if a collision occurs
            game_over = True

        else:

            # Add the new head at the beginning
            # of the snake list

            snake.insert(0, new_head)

            # ----------------------------------
            # HANDLE FOOD
            # ----------------------------------

            if eating:

                # Increase score when food is eaten
                score += 10

                # Generate new food
                food = generate_food()

                # Check if the board is completely full
                if food is None:
                    game_over = True

            else:

                # Remove the last segment
                # This makes the snake move without growing

                snake.pop()


    # --------------------------------------
    # C. DRAW EVERYTHING ON THE SCREEN
    # --------------------------------------

    # Clear the screen
    screen.fill(BLACK)

    # ----------------------------------
    # DRAW THE SNAKE
    # ----------------------------------

    for segment in snake:

        pygame.draw.rect(
            screen,              # Surface
            GREEN,               # Color
            (
                segment[0],      # X position
                segment[1],      # Y position
                CELL_SIZE,       # Width
                CELL_SIZE        # Height
            )
        )

    # ----------------------------------
    # DRAW THE FOOD
    # ----------------------------------

    if food is not None:

        pygame.draw.rect(
            screen,
            RED,
            (
                food[0],
                food[1],
                CELL_SIZE,
                CELL_SIZE
            )
        )

    # ----------------------------------
    # DISPLAY SCORE
    # ----------------------------------

    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    # Draw score at the top-left corner
    screen.blit(score_text, (10, 10))

    # ----------------------------------
    # DISPLAY GAME OVER
    # ----------------------------------

    if game_over:

        message = font.render(
            "GAME OVER",
            True,
            RED
        )

        screen.blit(message, (220, 280))

    # Update the display
    pygame.display.update()

    # Control game speed (10 frames per second)
    clock.tick(10)


# ==========================================
# 8. CLOSE THE GAME
# ==========================================

pygame.quit()
