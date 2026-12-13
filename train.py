
import pickle

from environment import SnakeGame
from agent import QLearningAgent


# Create environment and agent
game = SnakeGame()
agent = QLearningAgent()


# Training settings
episodes = 10000
max_steps = 1000


# Training loop
for episode in range(episodes):

    # Start a new game
    state = game.reset()

    total_reward = 0
    steps = 0
    done = False

    while not done and steps < max_steps:

        # Choose action
        action = agent.get_action(state)

        # Perform action
        next_state, reward, done = game.step(action)

        # Learn from the experience
        agent.update(state, action, reward, next_state, done)

        # Update state
        state = next_state

        total_reward += reward
        steps += 1

    # Gradually reduce exploration
    agent.epsilon = max(0.01, agent.epsilon * 0.995)

    # Print progress
    if (episode + 1) % 50 == 0:
        print(
            f"Episode: {episode + 1}, "
            f"Score: {game.score}, "
            f"Reward: {total_reward}, "
            f"Epsilon: {agent.epsilon:.3f}"
        )


# Save the Q-table
with open("q_table.pkl", "wb") as file:
    pickle.dump(agent.q_table, file)


print("\nTraining completed!")
print("Q-table saved successfully.")
