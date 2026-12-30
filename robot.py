import numpy as np
from scipy.stats import norm

class Robot:

    def __init__(self, position, waypoints, speed, noise_std=0.0, arrival_tolerance=0.2, seed=None):
        if speed <= 0:
            raise ValueError("Speed has to be more than 0.")

        self.rng = np.random.default_rng(seed)
        self.arrival_tolerance = arrival_tolerance
        self.noise_std = noise_std
        self.position = np.array(position, dtype=float)
        self.waypoints = np.array(waypoints, dtype=float)
        self.speed = speed
        arrival_tolerance=0.2

        self.current_waypoint = 0
        self.target = self.waypoints[self.current_waypoint]
        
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
        noise = norm.rvs(loc=0,scale=self.noise_std, size=2, random_state=self.rng)
        step = min(self.calculate_distance(), self.speed)
        self.position += (self.normalize_direction()* step)+noise

    def has_arrived(self):
        return self.calculate_distance() < self.arrival_tolerance

    def next_waypoint(self):
        if self.current_waypoint + 1 < len(self.waypoints):
            self.current_waypoint += 1
            self.target = self.waypoints[self.current_waypoint]

    def mission_completed(self):
        return (self.current_waypoint == len(self.waypoints)-1 and self.has_arrived())

    
    
