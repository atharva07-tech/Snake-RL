
import random


class QLearningAgent:

    def __init__(self, learning_rate=0.05, discount_factor=0.9, epsilon=1.0):

        # How quickly the agent learns
        self.lr = learning_rate

        # Importance of future rewards
        self.gamma = discount_factor

        # Probability of exploring random actions
        self.epsilon = epsilon

        # Q-table: stores state-action values
        self.q_table = {}


    def get_q_values(self, state):

        # If this state is new, initialize all 3 actions to zero
        if state not in self.q_table:
            self.q_table[state] = [0.0, 0.0, 0.0]

        return self.q_table[state]


    def get_action(self, state):

        # Get Q-values for the current state
        q_values = self.get_q_values(state)

        # Exploration: sometimes choose a random action
        if random.random() < self.epsilon:
            return random.randint(0, 2)

        # Exploitation: choose the action with the highest Q-value
        best_value = max(q_values)

        # Find all actions tied for the highest value
        best_actions = [
            action
            for action in range(3)
            if q_values[action] == best_value
        ]

        return random.choice(best_actions)


    def update(self, state, action, reward, next_state, done):

        # Current Q-value
        current_q = self.get_q_values(state)[action]

        # No future reward if the game has ended
        if done:
            max_future_q = 0

        else:
            # Highest Q-value in the next state
            max_future_q = max(self.get_q_values(next_state))

        # Q-learning formula
        new_q = current_q + self.lr * (
            reward + self.gamma * max_future_q - current_q
        )

        # Update the Q-table
        self.q_table[state][action] = new_q
