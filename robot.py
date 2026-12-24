import numpy as np

class Robot:

    def __init__(self, position, waypoints, speed):
        if speed <= 0:
            raise ValueError("Speed has to be more than 0.")
        
        self.position = np.array(position, dtype=float)
        self.waypoints = np.array(waypoints, dtype=float)
        self.speed = speed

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
        step = min(self.calculate_distance(), self.speed)
        self.position += (self.normalize_direction()* step)

    def has_arrived(self):
        return self.calculate_distance() < 1e-6

    def next_waypoint(self):
        if self.current_waypoint + 1 < len(self.waypoints):
            self.current_waypoint += 1
            self.target = self.waypoints[self.current_waypoint]

    def mission_completed(self):
        return (self.current_waypoint == len(self.waypoints)-1 and self.has_arrived())

    
    
