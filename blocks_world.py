"""Blocks World planner.

A block can only be moved if nothing is on top of it (it is "clear"), and it
can only be placed on the table or on another clear block. The planner
unstacks misplaced blocks onto the table, then builds the goal towers from
the bottom up.
"""


class BlocksWorld:
    def __init__(self, state, goal):
        self.state = dict(state)   # block -> what it sits on ("table" or a block)
        self.goal = goal

    def is_clear(self, block):
        return all(below != block for below in self.state.values())

    def is_correct(self, block):
        """A block is correct if it and everything under it match the goal."""
        if self.state[block] != self.goal[block]:
            return False
        below = self.goal[block]
        return below == "table" or self.is_correct(below)

    def is_goal_state(self):
        return self.state == self.goal

    def move(self, block, destination):
        print(f"Move {block} from {self.state[block]} to {destination}")
        self.state[block] = destination

    def plan_moves(self):
        print("Initial state:", self.state)
        while not self.is_goal_state():
            # 1. Put a clear block straight into its goal position if possible.
            for block in self.state:
                if self.is_correct(block) or not self.is_clear(block):
                    continue
                target = self.goal[block]
                if target == "table" or (self.is_correct(target) and self.is_clear(target)):
                    self.move(block, target)
                    break
            else:
                # 2. Otherwise unstack a misplaced clear block onto the table.
                for block in self.state:
                    if not self.is_correct(block) and self.is_clear(block) and self.state[block] != "table":
                        self.move(block, "table")
                        break
        print("Goal state reached:", self.state)


if __name__ == "__main__":
    start = {"A": "B", "B": "table", "C": "table"}   # A on B; C alone
    goal = {"A": "B", "B": "C", "C": "table"}        # A on B on C
    BlocksWorld(start, goal).plan_moves()
