# Custom Exception for Salary Restriction
class SalaryRestrictionError(Exception):
    def __init__(self, message="Access denied: Salary less than ₹1,00,000"):
        self.message = message
        super().__init__(self.message)


# Car Class (Encapsulation of Car Details)
class Car:
    def __init__(self, brand, model, price, fuel_type, transmission, color):
        self.brand = brand
        self.model = model
        self.price = price
        self.fuel_type = fuel_type
        self.transmission = transmission
        self.color = color

    def get_details(self):
        return (f"Brand: {self.brand}, Model: {self.model}, Price: ₹{self.price}, "
                f"Fuel: {self.fuel_type}, Transmission: {self.transmission}, Color: {self.color}")


# Showroom Class
class Showroom:
    def __init__(self):
        self.inventory = []

    # Add (Buy) a Car
    def add_car(self, car):
        self.inventory.append(car)
        print(f"{car.model} has been added to the showroom.")

    # Sell a Car
    def sell_car(self, model_name):
        for car in self.inventory:
            if car.model.lower() == model_name.lower():
                self.inventory.remove(car)
                print(f"{car.model} has been sold and removed from inventory.")
                return
        print("Car not found in inventory!")

    # View Available Cars
    def view_cars(self):
        if not self.inventory:
            print("No cars available in the showroom.")
        else:
            print("\nAvailable Cars:")
            for idx, car in enumerate(self.inventory, start=1):
                print(f"{idx}. {car.model} ({car.brand}) - ₹{car.price}")

    # Display Car Details with Salary-Based Access
    def display_car_details(self, model_name, salary):
        if salary < 100000:
            raise SalaryRestrictionError()

        for car in self.inventory:
            if car.model.lower() == model_name.lower():
                print("\nCar Details:")
                print(car.get_details())
                return
        print("Car not found in inventory!")


# Main Menu-Driven Program
def main():
    showroom = Showroom()

    # Preloaded Cars
    showroom.add_car(Car("Toyota", "Fortuner", 3500000, "Diesel", "Automatic", "White"))
    showroom.add_car(Car("Hyundai", "Creta", 1500000, "Petrol", "Manual", "Black"))
    showroom.add_car(Car("Tata", "Nexon", 1200000, "Electric", "Automatic", "Blue"))

    while True:
        print("\n===== Car Showroom Management =====")
        print("1. View Available Cars")
        print("2. Display Car Details")
        print("3. Buy a Car (Add to Showroom)")
        print("4. Sell a Car (Remove from Showroom)")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            showroom.view_cars()

        elif choice == "2":
            model_name = input("Enter car model name: ")
            try:
                salary = int(input("Enter your salary: "))
                showroom.display_car_details(model_name, salary)
            except SalaryRestrictionError as e:
                print(e)
            except ValueError:
                print("Invalid salary input!")

        elif choice == "3":
            brand = input("Enter Car Brand: ")
            model = input("Enter Car Model: ")
            price = int(input("Enter Car Price: "))
            fuel = input("Enter Fuel Type: ")
            transmission = input("Enter Transmission (Manual/Automatic): ")
            color = input("Enter Color: ")

            showroom.add_car(Car(brand, model, price, fuel, transmission, color))

        elif choice == "4":
            model_name = input("Enter car model name to sell: ")
            showroom.sell_car(model_name)

        elif choice == "5":
            print("Exiting Showroom System. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
