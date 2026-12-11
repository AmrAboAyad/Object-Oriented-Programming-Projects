# ---> Classes
# Represents a physical delivery address with its data members (attributes) and address-formatting behavior.
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city ; self.street = street
        self.building_number = building_number
    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"
# Represents a shipment using underscore-prefixed attributes
class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self._description = "" ; self.set_description(description)
        self._weight = 0 ; self.set_weight(weight)
        if delivery_fee > 0:
            self._delivery_fee = delivery_fee  
        else:
            0
        self.destination = destination
    def get_tracking_code(self):
        return self._tracking_code
    def get_description(self):
        return self._description
    def set_description(self, new_description):
        if new_description != "":
            self._description = new_description
    def get_weight(self):
        return self._weight
    def set_weight(self, new_weight):
        if new_weight > 0:
            self._weight = new_weight
    def get_delivery_fee(self):
        return self._delivery_fee
    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee
    def get_estimated_cost(self):
        return self._delivery_fee + (self._weight * 5)
    def print_shipment(self):
        print(f"Tracking Code: {self._tracking_code}") ; print(f"Description: {self._description}")
        print(f"Weight: {self._weight} KG") ; print(f"Delivery Fee: {self._delivery_fee} EGP")
        print(f"Destination: {self.destination.get_full_address()}") ; print(f"Estimated Cost: {self.get_estimated_cost()} EGP")
# Stores up to 10 shipments in a list
class DeliveryCenter:
    def __init__(self):
        self._shipments = [None] * 10
    def get_shipment(self, index):
        if index < 0 or index >= 10:
            return None
        return self._shipments[index]
    def set_shipment(self, index, shipment):
        if index < 0 or index >= 10:
            return
        self._shipments[index] = shipment
    def add_shipment(self, shipment):
        for i in range(10):
            if self._shipments[i] is None:
                self._shipments[i] = shipment
                return True
        return False
# main
# Runs the console application
def __main__():
    center = DeliveryCenter()
    for i in range(10):
        print(f"Enter Shipment {i + 1} Data")
        tracking_code = input("Tracking Code: ") ; description = input("Description: ")
        weight = float(input("Weight: ")) ; delivery_fee = float(input("Delivery Fee: "))
        city = str(input("City: ")) ; street = str(input("Street: ")) ; building_number = int(input("Building Number: "))
        address = DeliveryAddress(city, street, building_number)
        shipment = Shipment(tracking_code, description, weight, delivery_fee, address)
        if center.add_shipment(shipment):
            print("Shipment added successfully.")
        else:
            print("Delivery center is full.")
            break
        choice = input("Do you want to add another shipment (True/False)? ").strip().lower()
        if choice != "true":
                break
    print("All Shipments")
    print("---------------")
    for i in range(3):
        shipment = center.get_shipment(i)
        if shipment is not None:
            shipment.print_shipment()
            print("---------------")
    search_code = input("Enter a tracking code to search: ")
    found = None
    for i in range(10):
        shipment = center.get_shipment(i)
        if shipment is not None and shipment.get_tracking_code() == search_code:
            found = shipment
            break
    if found is not None:
        print(f"Shipment found: {found.get_tracking_code()}")
        print(found.get_description())
        print("Address:", address.get_full_address())
    else:
        print("Shipment not found")
__main__()