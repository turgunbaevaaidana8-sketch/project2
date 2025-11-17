class Beverage:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class VendingMachine:
    def __init__(self):
        self.b1 = Beverage("Coke", 2.75)
        self.b2 = Beverage("Sprite", 2.50)
        self.b3 = Beverage("Water", 1.50)
        self.b4 = Beverage("Starbucks coffee", 3.00)
        self.b5 = Beverage("Arizona tea", 1.75)
        self.b6 = Beverage("Energy drink", 3.50)

    def show_menu(self):
        print("1.", self.b1.name, "-", self.b1.price)
        print("2.", self.b2.name, "-", self.b2.price)
        print("3.", self.b3.name, "-", self.b3.price)
        print("4.", self.b4.name, "-", self.b4.price)
        print("5.", self.b5.name, "-", self.b5.price)
        print("6.", self.b6.name, "-", self.b6.price)
        print("--------------")

    def display(self):
        while True:
            self.show_menu()
            choice = input("Choose a drink (1-6): ")

            if choice == "1":
                drink = self.b1
            elif choice == "2":
                drink = self.b2
            elif choice == "3":
                drink = self.b3
            elif choice == "4":
                drink = self.b4
            elif choice == "5":
                drink = self.b5
            elif choice == "6":
                drink = self.b6
            else:
                print("Invalid choice.")
                continue
            print("You chose:", drink.name, "\nPrice:", drink.price)
            money = float(input("Insert money or tap to pay: "))

            if money < drink.price:
                print("Not enough funds. Please enter more.")
            elif money == drink.price:
                print("Vending", drink.name)
            else:
                print("Vending", drink.name)
                print("Returning change in the amount of:", money - drink.price)

            print("Thank you!\n")


vm = VendingMachine()
vm.display()
