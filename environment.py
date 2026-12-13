
import random


class SnakeGame:

    def __init__(self, width=600, height=600, cell_size=20):

        # Game dimensions
        self.width = width
        self.height = height
        self.cell_size = cell_size

        # Number of cells along each axis
        self.grid_width = width // cell_size
        self.grid_height = height // cell_size

        # Start a new game
        self.reset()


    def reset(self):

        # Initial snake position
        self.snake = [
            (self.grid_width // 2, self.grid_height // 2),
            (self.grid_width // 2 - 1, self.grid_height // 2),
            (self.grid_width // 2 - 2, self.grid_height // 2)
        ]

        # Initial direction: right
        self.direction = (1, 0)

        # Generate food
        self.food = self.generate_food()

        # Reset score
        self.score = 0

        # Reset step counter
        self.steps = 0

        # Return initial state
        return self.get_state()


    def generate_food(self):

        # Find all empty cells
        empty_cells = [
            (x, y)
            for x in range(self.grid_width)
            for y in range(self.grid_height)
            if (x, y) not in self.snake
        ]

        # Select a random empty cell
        if empty_cells:
            return random.choice(empty_cells)

        return None


    def turn(self, action):

        # Current direction
        dx, dy = self.direction

        # Action 0: Straight
        if action == 0:
            return

        # Action 1: Turn right
        elif action == 1:
            self.direction = (-dy, dx)

        # Action 2: Turn left
        elif action == 2:
            self.direction = (dy, -dx)

        else:
            raise ValueError("Invalid action")


    def step(self, action):

        # Apply the selected action
        self.turn(action)

        # Current head position
        head_x, head_y = self.snake[0]

        dx, dy = self.direction

        # Calculate new head position
        new_head = (head_x + dx, head_y + dy)

        # Check whether snake eats food
        eating = new_head == self.food

        # Check wall collision
        wall_collision = (
            new_head[0] < 0 or
            new_head[0] >= self.grid_width or
            new_head[1] < 0 or
            new_head[1] >= self.grid_height
        )

        # Check body collision
        # Moving into the current tail cell is allowed
        # if the snake is not eating.
        body_to_check = self.snake if eating else self.snake[:-1]

        self_collision = new_head in body_to_check

        # Default reward
        reward = 0

        # Game over
        if wall_collision or self_collision:

            reward = -10

            return self.get_state(), reward, True

        # Move snake
        self.snake.insert(0, new_head)

        # Eating food
        if eating:

            reward = 10
            self.score += 1

            # Generate new food
            self.food = self.generate_food()

            # Board completely filled
            if self.food is None:
                return self.get_state(), reward, True

        else:

            # Remove tail to maintain snake length
            self.snake.pop()

        self.steps += 1

        # Return updated state
        return self.get_state(), reward, False


    def get_state(self):

        # Current head position
        head_x, head_y = self.snake[0]

        # Current movement direction
        dx, dy = self.direction

        # Food position
        food_x, food_y = self.food if self.food is not None else (-1, -1)

        # State information
        state = [
            # Food is to the left
            food_x < head_x,

            # Food is to the right
            food_x > head_x,

            # Food is above
            food_y < head_y,

            # Food is below
            food_y > head_y,

            # Current direction
            dx == -1,
            dx == 1,
            dy == -1,
            dy == 1,

            # Danger straight ahead
            self.is_danger(dx, dy),

            # Danger to the right
            self.is_danger(-dy, dx),

            # Danger to the left
            self.is_danger(dy, -dx)
        ]

        return tuple(int(value) for value in state)


    def is_danger(self, dx, dy):

        # Calculate the next position
        head_x, head_y = self.snake[0]

        next_position = (head_x + dx, head_y + dy)

        # Check wall collision
        if (
            next_position[0] < 0 or
            next_position[0] >= self.grid_width or
            next_position[1] < 0 or
            next_position[1] >= self.grid_height
        ):
            return True

        # Check body collision
        # The tail moves away on a non-eating step.
        if next_position == self.snake[-1] and next_position != self.food:
            return False

        return next_position in self.snake[:-1]



'''
1. AI observes the current state.
2. AI chooses an action.
3. Environment executes that action.
4. Environment gives feedback (reward).
5. AI learns from that feedback.
6. Repeat.
'''
