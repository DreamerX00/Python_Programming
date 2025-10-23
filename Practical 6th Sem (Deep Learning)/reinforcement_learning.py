import numpy as np

# Define the environment
class Environment:
    def __init__(self, n_states, n_actions, goal_state):
        self.n_states = n_states
        self.n_actions = n_actions
        self.goal_state = goal_state
        self.reward_matrix = np.zeros((n_states, n_actions))
        
    def set_reward(self, state, action, reward):
        self.reward_matrix[state, action] = reward
        
    def get_reward(self, state, action):
        return self.reward_matrix[state, action]
    
    def is_goal_state(self, state):
        return state == self.goal_state

# Q-learning agent
class QLearningAgent:
    def __init__(self, n_states, n_actions, epsilon=0.1, alpha=0.1, gamma=0.9):
        self.n_states = n_states
        self.n_actions = n_actions
        self.epsilon = epsilon
        self.alpha = alpha
        self.gamma = gamma
        self.q_table = np.zeros((n_states, n_actions))
        
    def choose_action(self, state):
        if np.random.uniform(0, 1) < self.epsilon:
            return np.random.randint(0, self.n_actions)
        else:
            return np.argmax(self.q_table[state])
        
    def update_q_table(self, state, action, reward, next_state):
        old_q_value = self.q_table[state, action]
        td_target = reward + self.gamma * np.max(self.q_table[next_state])
        self.q_table[state, action] = (1 - self.alpha) * old_q_value + self.alpha * td_target
        
# Train the agent
def train_agent(env, agent, max_episodes=1000, max_steps=100):
    for episode in range(max_episodes):
        state = 0  # starting state
        for step in range(max_steps):
            action = agent.choose_action(state)
            reward = env.get_reward(state, action)
            next_state = state + 1 if action == 1 else state  # move right
            agent.update_q_table(state, action, reward, next_state)
            state = next_state
            if env.is_goal_state(state):
                print(f"Episode {episode+1} finished after {step+1} steps.")
                break

# Test the trained agent
def test_agent(env, agent, max_steps=100):
    state = 0  # starting state
    for step in range(max_steps):
        action = agent.choose_action(state)
        next_state = state + 1 if action == 1 else state  # move right
        print(f"Step {step+1}: State {state} -> Action {action} -> Next State {next_state}")
        state = next_state
        if env.is_goal_state(state):
            print("Goal reached!")
            break

# Create environment and agent
env = Environment(n_states=5, n_actions=2, goal_state=4)
env.set_reward(3, 1, 100)  # set high reward for reaching goal state
agent = QLearningAgent(n_states=5, n_actions=2)

# Train the agent
train_agent(env, agent)

# Test the trained agent
print("\nTesting the trained agent:")
test_agent(env, agent)
