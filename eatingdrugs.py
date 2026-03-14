class Vehicle:
    def __init__(self, name, capacity, fare_per_person):
        self.name = name
        self.capacity = capacity
        self.fare_per_person = fare_per_person

    def fare(self):
        return self.capacity * self.fare_per_person


class Bus(Vehicle):
    def fare(self):
        base_fare = super().fare()
        return base_fare + (0.10 * base_fare)


school_bus = Bus("School Bus", 50, 20)
print(school_bus.fare())