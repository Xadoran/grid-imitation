import numpy as np

# GridWorldEnvironment class
class GridWorldEnvironment:
    def __init__(self, grid_size=(5, 5), obstacles=[], stochastic=False):
        self.grid_size = grid_size
        self.state_space = np.prod(grid_size)
        self.action_space = 4  # Four possible actions: Up, Down, Left, Right
        self.state = None
        self.obstacles = obstacles
        self.set_mdp()

    def set_mdp(self):

        """ DEFINE THE MDP HERE"""

        rows, cols = self.grid_size
        self.mdp = np.zeros((self.state_space, self.action_space), dtype=int)

        for s in range(self.state_space):
            r, c = divmod(s, cols)

            # Up
            new_r = max(r - 1, 0)
            self.mdp[s, 0] = new_r * cols + c

            # Down
            new_r = min(r + 1, rows - 1)
            self.mdp[s, 1] = new_r * cols + c

            # Left
            new_c = max(c - 1, 0)
            self.mdp[s, 2] = r * cols + new_c

            # Right
            new_c = min(c + 1, cols - 1)
            self.mdp[s, 3] = r * cols + new_c

    def reset(self):
        # Randomly select an initial state that is not an obstacle
        # Add your code here
        available_states = [s for s in range(self.state_space) if s not in self.obstacles]
        self.state = np.random.choice(available_states)
        return self.state


    def step(self, action):
        if self.state is None:
            raise Exception("You must call reset() before step()")

        # Define transitions for each action (move in the grid)
        next_state = self.state

        # Add your code here
        next_state = int(self.mdp[self.state, action])

        # Update the state if the next state is not an obstacle
        if next_state not in self.obstacles:
            self.state = next_state
        else:
            return self.state, -1, False  # Negative reward for hitting an obstacle

        # Define the reward function (e.g., reaching a goal state)
        done = (self.state == self.state_space - 1)  # Goal state
        reward = 1 if done else 0

        return self.state, reward, done

    def print(self):
        
        """ IMPLEMENT THE PRINT METHOD HERE """
        rows, cols = self.grid_size
        grid_repr = []
        for r in range(rows):
            row_cells = []
            for c in range(cols):
                idx = r * cols + c
                if idx == self.state:
                    cell = "A"  # agent
                elif idx == self.state_space - 1:
                    cell = "G"  # goal
                elif idx in self.obstacles:
                    cell = "X"  # obstacle
                else:
                    cell = "."
                row_cells.append(cell)
            grid_repr.append(" ".join(row_cells))
        print("\n".join(grid_repr))




class IcyGridWorldEnvironment(GridWorldEnvironment):
    def __init__(self, grid_size=(5, 5), obstacles=[]):
        super(GridWorldEnvironment, self).__init__()
        self.grid_size = grid_size
        self.state_space = np.prod(grid_size)
        self.action_space = 4  # Four possible actions: Up, Down, Left, Right
        self.state = None
        self.obstacles = obstacles
        self.set_mdp()

    def set_mdp(self):

        """ DEFINE THE ICY-STOCHASTIC MDP HERE """
