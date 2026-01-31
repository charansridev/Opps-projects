from abc import ABC, abstractmethod


class SmartDevice(ABC):
    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def turn_off(self):
        pass


class SmartLight(SmartDevice):
    def __init__(self, is_on, brightness):
        self.is_on = False
        self.brightness = brightness

    def turn_on(self):
        print(f"Light is now ON at {self.brightness}%")

    def turn_off(self):
        print("Light is OFF")


class SmartThermostat(SmartDevice):
    def __init__(self, is_on, temperature):
        self.is_on = False
        self.temperature = temperature

    def turn_on(self):
        print(f"Thermostat is active. Heating to {self.temperature} degrees.")

    def turn_off(self):
        print("Thermostat shutting down.")
# --- TEST CASES ---


print("--- Test 1: The 'Enforcer' Check (Should Fail) ---")
# This proves Abstraction works! Python will STOP us from creating
# a raw "SmartDevice" because it's just a concept, not a real object.
try:
    generic_device = SmartDevice()
    print("❌ Error: I shouldn't be able to do this!")
except TypeError:
    print("✅ SUCCESS! Python blocked me from instantiating an abstract class.")


print("\n--- Test 2: The Working Light ---")
# SmartLight followed the rules (implemented turn_on/off), so it works.
kitchen_light = SmartLight(is_on=False, brightness=85)
kitchen_light.turn_on()
kitchen_light.turn_off()


print("\n--- Test 3: The Working Thermostat ---")
# SmartThermostat followed the rules too.
ac_unit = SmartThermostat(is_on=False, temperature=24)
ac_unit.turn_on()
