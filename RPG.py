class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def introduce(self):
        print(f"I am {self.name}, Health: {self.health}.")


class Warrior(Character):
    def __init__(self, name, health, strength):
        super().__init__(name, health)
        self.strength = strength

    def power_strike(self, target):
        print(
            f"{self.name} attack {target} with Power Strike! Deals {self.strength} damage.")


class Mage(Character):
    def __init__(self, name, health, mana):
        super().__init__(name, health)
        self.mana = mana

    def cast_spell(self, target):
        print(f"{self.name} casts Fireball on {target}! Spends {self.mana} mana.")

# --- TEST CASES ---


# 1. Create the Characters (Child Classes)
# Warrior: Name="Thor", Health=100, Strength=50
thor = Warrior("Thor", 100, 50)

# Mage: Name="Merlin", Health=80, Mana=120
merlin = Mage("Merlin", 80, 120)

print("--- Test 1: Inheritance (Using Parent Methods) ---")
# Both can use introduce() because they inherited it from Character
thor.introduce()
merlin.introduce()

print("\n--- Test 2: Unique Abilities (Child Methods) ---")
# The Warrior attacks
thor.power_strike("Thanos")

# The Mage casts a spell
merlin.cast_spell("Voldemort")

# --- OPTIONAL: Demonstrate what happens if you mix them up ---
# print("\n--- Test 3: Error Check ---")
# thor.cast_spell("Enemy") # This would crash because Warriors don't have mana!
