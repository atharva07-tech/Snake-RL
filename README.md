# 🐍 Snake-RL | Snake AI using Reinforcement Learning

**An autonomous Snake-playing agent built from scratch using Python, Pygame and Tabular Q-Learning.**

Snake-RL is a Reinforcement Learning project in which an AI agent learns to play the classic Snake game through trial and error. The agent interacts with a custom game environment, receives rewards and penalties, and gradually improves its decision-making using the Q-learning algorithm.

The project demonstrates the fundamentals of Reinforcement Learning, including state representation, action selection, reward functions, exploration vs exploitation, and Q-value updates.

---

## 🚀 Project Overview

Unlike a traditional Snake game controlled by a human, this project features an autonomous agent that makes its own decisions.

The agent follows a continuous learning cycle:

1. Observes the current game state.
2. Selects an action.
3. Interacts with the game environment.
4. Receives a reward or penalty.
5. Updates its Q-table.
6. Repeats the process to improve its strategy.

The trained agent can subsequently play Snake independently using its learned Q-table.

## ✨ Features

- Classic Snake game implemented using Pygame.
- Custom Reinforcement Learning environment.
- Tabular Q-learning implemented from scratch.
- 11-feature binary state representation.
- Three-action decision space.
- Epsilon-greedy exploration strategy.
- Configurable learning rate and discount factor.
- Reward-based learning.
- Q-table saving and loading using Pickle.
- Separate training and visualization scripts.

---

## 🧠 Reinforcement Learning Architecture

The project follows the Agent–Environment interaction model.

```text
             ┌────────────────────┐
             │     AI AGENT       │
             │     agent.py       │
             └─────────┬──────────┘
                       │
                  Select Action
                       │
                       ▼
             ┌────────────────────┐
             │   ENVIRONMENT      │
             │   environment.py   │
             └─────────┬──────────┘
                       │
                New State + Reward
                       │
                       ▼
             ┌────────────────────┐
             │   Q-TABLE UPDATE   │
             │   Q-Learning       │
             └─────────┬──────────┘
                       │
                       ▼
                 Repeat Process
```

### 1. State Representation

The agent observes the game through an 11-feature binary state representation.

| Feature | Description |
|:---:|---|
| 1 | Food is to the left |
| 2 | Food is to the right |
| 3 | Food is above |
| 4 | Food is below |
| 5 | Snake is moving left |
| 6 | Snake is moving right |
| 7 | Snake is moving up |
| 8 | Snake is moving down |
| 9 | Danger straight ahead |
| 10 | Danger to the right |
| 11 | Danger to the left |

Each feature takes a value of either `0` or `1`.

Therefore, the theoretical state space contains:

\[
2^{11} = 2048
\]

possible states.

### 2. Action Space

The agent has three possible actions:

| Action | Description |
|:---:|---|
| 0 | Move straight |
| 1 | Turn right |
| 2 | Turn left |

The agent selects an action based on its current state and the corresponding Q-values.

### 3. Reward Function

The environment provides feedback to guide the agent.

| Event | Reward |
|---|---:|
| Eating food | +10 |
| Collision with wall | -10 |
| Collision with body | -10 |
| Normal movement | 0 |

### 4. Q-Learning Algorithm

The agent uses **Tabular Q-Learning**, a model-free Reinforcement Learning algorithm.

It maintains a Q-table that stores the estimated value of taking a particular action in a particular state.

The Q-learning update equation is:

\[
Q(s,a) \leftarrow Q(s,a) +
\alpha \left[r + \gamma \max_{a'}Q(s',a') - Q(s,a)\right]
\]

Where:

- \(Q(s,a)\): Current Q-value.
- \(\alpha\): Learning rate.
- \(\gamma\): Discount factor.
- \(r\): Immediate reward.
- \(s'\): Next state.
- \(a'\): Possible next action.

### 5. Exploration vs Exploitation

The agent uses an **epsilon-greedy strategy** to balance exploration and exploitation.

- **Exploration:** Selects random actions to discover potentially better strategies.
- **Exploitation:** Selects the action with the highest estimated Q-value.

During training, epsilon gradually decreases, allowing the agent to increasingly rely on its learned knowledge.

---

## 📂 Project Structure

```text
Snake-RL/
│
├── .gitignore
├── README.md
├── requirements.txt
│
├── game.py              # Human-controlled Snake game
├── environment.py       # Custom RL environment
├── test_environment.py  # Environment testing
├── agent.py             # Q-learning agent
├── train.py             # AI training process
├── play.py              # Visualize trained AI
│
└── q_table.pkl          # Saved trained Q-table
```

## ⚙️ Installation

### Prerequisites

- Python 3.10+
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/atharva07-tech/Snake-RL.git

cd Snake-RL
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🎮 Running the Project

### Step 1: Test the environment

```bash
python test_environment.py
```

This checks the environment's state representation, actions, rewards and game termination.

### Step 2: Train the AI

```bash
python train.py
```

The training script:

- Runs the agent through 1,000 episodes.
- Allows the agent to explore different actions.
- Updates the Q-table after every interaction.
- Gradually reduces the exploration rate.
- Saves the trained Q-table as `q_table.pkl`.

### Step 3: Watch the trained AI

```bash
python play.py
```

The visualization script loads the saved Q-table and allows the trained agent to play Snake automatically.

**Note:** Run the training script before visualization if you do not already have a saved Q-table.

---

## 🔧 Hyperparameters

The agent uses three main hyperparameters:

| Parameter | Default Value | Purpose |
|---|---:|---|
| Learning Rate (α) | 0.1 | Controls how much new information updates Q-values |
| Discount Factor (γ) | 0.9 | Determines the importance of future rewards |
| Exploration Rate (ε) | 1.0 initially | Controls the probability of random exploration |

These parameters can be modified to experiment with different learning behaviours.

---

## 🔮 Future Improvements

- Experiment with different reward functions.
- Improve the agent's state representation.
- Track average scores across training episodes.
- Visualize training performance using graphs.
- Experiment with Deep Q-Networks (DQN).
- Implement experience replay.
- Compare Tabular Q-Learning with Deep Reinforcement Learning.

---

## 📚 Concepts Explored

- Reinforcement Learning
- Q-Learning
- Agent–Environment Interaction
- State and Action Spaces
- Reward Functions
- Exploration vs Exploitation
- Epsilon-Greedy Strategy
- Temporal Difference Learning

---

## 🎯 Project Objective

This project was developed as a practical exploration of Reinforcement Learning, with the objective of understanding how an autonomous agent learns to make decisions through interaction, feedback, and repeated experience.

Rather than relying on a pre-trained model or an existing RL framework, the Q-learning algorithm and game environment are implemented in Python to understand the underlying learning process.

---

**Built with Python 🐍 | Pygame CE | Reinforcement Learning | Q-Learning**

**GitHub:** [atharva07-tech](https://github.com/atharva07-tech)