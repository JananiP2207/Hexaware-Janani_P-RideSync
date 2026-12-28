from abc import ABC, abstractmethod


class FareStrategy(ABC):

    @abstractmethod
    def calculate_fare(self, distance_km, base_fare, per_km_rate):
        pass


class StandardFareStrategy(FareStrategy):

    def calculate_fare(self, distance_km, base_fare, per_km_rate):
        fare = base_fare + (distance_km * per_km_rate)
        return round(fare, 2)


class SurgeFareStrategy(FareStrategy):

    def __init__(self, surge_multiplier):
        self.surge_multiplier = surge_multiplier

    def calculate_fare(self, distance_km, base_fare, per_km_rate):
        normal_fare = base_fare + (distance_km * per_km_rate)
        surge_fare = normal_fare * self.surge_multiplier
        return round(surge_fare, 2)