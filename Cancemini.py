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
        self._tracking_code = tracking_code ;  self._description = ""  ; self.set_description(description) 
        self._weight = 0 ; self.set_weight(weight)
        if delivery_fee > 0: self._delivery_fee = delivery_fee  
        else: 0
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
# Inherits from Shipment to represent a standard shipment without extra fees
class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
    def print_shipment(self):
        print("Standard Shipment")
        super().print_shipment()
# Inherits from Shipment and adds an extra fee
class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self._extra_fee = 0
        self.set_extra_fee(extra_fee)
    def get_extra_fee(self):
        return self._extra_fee
    def set_extra_fee(self, new_extra_fee):
        if new_extra_fee >= 0:
            self._extra_fee = new_extra_fee
    def get_estimated_cost(self):
        return self._delivery_fee + (self._weight * 5) + self._extra_fee
    def print_shipment(self):
        print("Express Shipment") ; print(f"Tracking Code: {self._tracking_code}") ; print(f"Description: {self._description}")
        print(f"Weight: {self._weight} KG") ; print(f"Delivery Fee: {self._delivery_fee} EGP") ; print(f"Extra Fee: {self._extra_fee} EGP")
        print(f"Destination: {self.destination.get_full_address()}") ; print(f"Estimated Cost: {self.get_estimated_cost()} EGP")
# Inherits from Shipment and adds a destination country and customs fee
class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self._destination_country = ""
        self.set_destination_country(destination_country)
        self._customs_fee = 0
        self.set_customs_fee(customs_fee)
    def get_destination_country(self):
        return self._destination_country
    def set_destination_country(self, new_country):
        if new_country is not None and str(new_country).strip() != "":
            self._destination_country = new_country
    def get_customs_fee(self):
        return self._customs_fee
    def set_customs_fee(self, new_customs_fee):
        if new_customs_fee >= 0:
            self._customs_fee = new_customs_fee
    def get_estimated_cost(self):
        return self._delivery_fee + (self._weight * 5) + self._customs_fee
    def print_shipment(self):
        print("International Shipment") ; print(f"Tracking Code: {self._tracking_code}") ; print(f"Description: {self._description}")
        print(f"Weight: {self._weight} KG") ; print(f"Delivery Fee: {self._delivery_fee} EGP")
        print(f"Destination Country: {self._destination_country}") ; print(f"Destination: {self.destination.get_full_address()}")
        print(f"Customs Fee: {self._customs_fee} EGP") ; print(f"Estimated Cost: {self.get_estimated_cost()} EGP")
# Stores up to 20 shipments in a list
class DeliveryCenter:
    def __init__(self, center_name=""):
        self.center_name = center_name
        self._shipments = [None] * 20
    def get_shipment(self, index):
        if index < 0 or index >= 20:
            return None
        return self._shipments[index]
    def set_shipment(self, index, shipment):
        if index < 0 or index >= 20:
            return
        self._shipments[index] = shipment
    def add_shipment(self, shipment):
        for i in range(20):
            if self._shipments[i] is None:
                self._shipments[i] = shipment
                return True
        return False
    def remove_shipment(self, tracking_code):
        for i in range(20):
            ship = self._shipments[i]
            if ship is not None and ship.get_tracking_code() == tracking_code:
                self._shipments[i] = None
                return True
        return False
    def print_all_shipments(self):
        print(f"Delivery Center {self.center_name}")
        print("---")
        for i in range(20):
            ship = self._shipments[i]
            if ship is not None:
                ship.print_shipment()
                print("---")
# main
# Runs the console application
def __main__():
    center_name = input("Enter Delivery Center Name: ")
    center = DeliveryCenter(center_name)

    while True:
        ship_type = input("Enter Shipment Type (Standard/Express/International): ").strip().lower()
        shipment = None
# Standard Shipment
        if ship_type == "standard":
            print("Enter Standard Shipment Data")
            tracking_code = input("Tracking Code: ") ; description = input("Description: ") ; weight = float(input("Weight: "))
            delivery_fee = float(input("Delivery Fee: ")) ; city = input("City: ") ; street = input("Street: ")
            building = int(input("Building Number: "))
            address = DeliveryAddress(city, street, building)
            shipment = StandardShipment(tracking_code, description, weight, delivery_fee, address)
# Express Shipment
        elif ship_type == "express":
            print("Enter Express Shipment Data")
            tracking_code = input("Tracking Code: ") ; description = input("Description: ") ; weight = float(input("Weight: "))
            delivery_fee = float(input("Delivery Fee: ")) ; extra_fee = float(input("Extra Fee: ")) ; city = input("City: ")
            street = input("Street: ") ; building = int(input("Building Number: "))
            address = DeliveryAddress(city, street, building)
            shipment = ExpressShipment(tracking_code, description, weight, delivery_fee, address, extra_fee)
# International Shipment
        elif ship_type == "international":
            print("Enter International Shipment Data")
            tracking_code = input("Tracking Code: ") ; description = input("Description: ")
            weight = float(input("Weight: ")) ; delivery_fee = float(input("Delivery Fee: "))
            country = input("Destination Country: ") ; customs_fee = float(input("Customs Fee: "))
            city = input("City: ") ; street = input("Street: ") ; building = int(input("Building Number: "))
            address = DeliveryAddress(city, street, building)
            shipment = InternationalShipment(tracking_code, description, weight, delivery_fee, address, country, customs_fee)
        else:
            print("Invalid Input.")
        if shipment is not None:
            if center.add_shipment(shipment):
                print("Shipment Added Successfully.")
            else:
                print("Delivery center is full.")
                break
        choice = input("Do you want to add another shipment (True/False)? ").strip().lower()
        if choice != "true":
            break
    print("All Shipments")
    print("-------------")
    center.print_all_shipments()
# Search using existing tracking code
    search_code = input("Enter a tracking code to search: ")
    found = None
    for i in range(20):
        ship = center.get_shipment(i)
        if ship is not None and ship.get_tracking_code() == search_code:
            found = ship
            break
    if found is not None:
        print(f"Shipment found: {found.get_tracking_code()}") ; print(found.get_description())
        print("Address:", address.get_full_address())
    else:
        print("Shipment not found")
# Remove one shipment using its tracking code
    while True:
        another_choice = input("Want to remove a Shipment? (True/False) ").strip().lower()
        if another_choice != "true":
            break
        remove_code = input("Enter a tracking code to remove: ")
        if center.remove_shipment(remove_code):
            print("Shipment removed successfully.")
            break
        else:
            print("Shipment not found")
            break
# Print remaining shipments
        print("Remaining Shipments:")
        center.print_all_shipments()

__main__()