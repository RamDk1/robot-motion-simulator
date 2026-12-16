import numpy as np

class Robot:

    def __init__(self, position, target, speed):
        if speed <= 0:
            raise ValueError("Speed has to be more than 0.")
        self.position = np.array(position, dtype=float)
        self.target = np.array(target, dtype=float)
        self.speed = speed

    def calculate_Direction(self):
        return self.target - self.position

    def calculate_distance(self):
        return np.linalg.norm(self.calculate_Direction())
    
    def normalize_direction(self):
        distance = self.calculate_distance()
        if self.calculate_distance() == 0:
            return self.calculate_Direction()
        return self.calculate_Direction() / distance

    def move(self):
        step = min(self.calculate_distance(), self.speed)
        self.position += (self.normalize_direction()* step)
        

    def has_arrived(self):
        return self.calculate_distance() < 0.00001