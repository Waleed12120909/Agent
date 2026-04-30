class LoopDetector:
    def __init__(self, max_steps: int = 8):
        self.max_steps = max_steps
        self.steps = 0

    def step(self) -> bool:
        self.steps += 1
        return self.steps <= self.max_steps
