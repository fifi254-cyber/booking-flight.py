class Flight:
    
    def __init__(self, capacity):
        self.capacity = capacity
        self.passengers = []

    def open_seats(self):
        return self.capacity > len(self.passengers)

    def add_passenger(self, name):
        if not self.open_seats():
            return False

        self.passengers.append(name)
        return True


# Create a flight with 3 seats
flight = Flight(3)

# List of people trying to board
people = ["Felister", "David", "Ken", "Evan", "Grace"]

# Add passengers
for person in people:
    if flight.add_passenger(person):
        print(f"Added {person} to flight successfully.")
    else:
        print(f"No available seats for {person}.")