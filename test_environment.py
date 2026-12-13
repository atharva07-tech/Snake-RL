
from environment import SnakeGame

# Create environment
game = SnakeGame()

# Start a new game
state = game.reset()

print("Initial state:", state)

# Perform 10 random actions
for i in range(10):

    action = i % 3

    new_state, reward, done = game.step(action)

    print("Action:", action)
    print("New state:", new_state)
    print("Reward:", reward)
    print("Game over:", done)
    print("----------------")

    if done:
        break
