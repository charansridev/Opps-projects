class CoffeeMachine:
    MENU = {
        "espresso": {"water": 50, "beans": 18},
        "americano": {"water": 200, "beans": 18},
        "filter": {"water": 250, "beans": 15}
    }

    def __init__(self, water_level, coffee_beans):
        self.water_level = water_level
        self.coffee_beans = coffee_beans
        self.is_on = False

    def turn_on(self):
        if self.is_on:
            print("Machine is already on")
        else:
            self.is_on = True

    def turn_off(self):
        if not self.is_on:
            print("Machine is already off")
        else:
            self.is_on = False

    def refill_water(self, amount):
        self.water_level = + amount

    def refill_coffee_beans(self, amount):
        self.coffee_beans = + amount

    def make_coffee(self, coffee_type):
        if not self.is_on:
            print("Machine is OFF. Please turn it on.")
            return

        recipe = self.MENU.get(coffee_type)

        if not recipe:
            print("Sorry we don't make it")
            return

        if self.water_level >= recipe["water"] and self.coffee_beans >= recipe["beans"]:
            self.water_level -= recipe["water"]
            self.coffee_beans -= recipe["beans"]
            print(f"Brewing your {coffee_type}! Enjoy.")

        else:
            print("Error: Not enough water or beans. Please refill.")


my_machine = CoffeeMachine(1000, 500)
my_machine.turn_on()
my_machine.make_coffee("espresso")
my_machine.make_coffee("latte")
my_machine.refill_water(200)
