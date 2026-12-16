import numpy as np

class Robot:

    def __init__(self, position, target, speed):
        self.position = np.array(position, dtype=float)
        self.target = np.array(target, dtype=float)
        self.speed = speed

    def calculateDirection(self):
        return self.target - self.position

    def calculate_distance(self):
        return np.linalg.norm(self.calculateDirection())
    
    def normalize_direction(self):
        distance = self.calculate_distance()
        if self.calculate_distance() == 0:
            return self.calculateDirection()
        return self.calculateDirection() / distance

    def move(self):
        step = min(self.calculate_distance(), self.speed)
        self.position += (self.normalize_direction()* step)
        

    def has_arrived(self):
        return self.calculate_distance() < 0.00001