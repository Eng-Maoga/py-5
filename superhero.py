# Parent class
class Hero:
    def __init__(self, name, power):  # Fixed: changed _init_ to __init__
        self.name = name
        self.power = power
        self.__secret_identity = "Unknown"  # encapsulation (private attribute)

    def display_info(self):
        print(f"{self.name} has the power of {self.power}.")

    def set_secret_identity(self, identity):
        self.__secret_identity = identity

    def reveal_identity(self):
        print(f"{self.name}'s secret identity is {self.__secret_identity}")


# Child class (inherits from Hero)
class Superhero(Hero):
    def __init__(self, name, power, strength):  # Fixed: changed _init_ to __init__
        super().__init__(name, power)   # call parent constructor
        self.strength = strength

    # Polymorphism (overriding display_info)
    def display_info(self):
        super().display_info()
        print(f"Strength level: {self.strength}")

    def fight(self):
        if self.strength > 80:
            print(f"{self.name} wins the battle with mighty {self.power}!")
        else:
            print(f"{self.name} needs more training to be stronger.")

    def train(self):
        self.strength += 10
        print(f"{self.name} trained hard! New strength: {self.strength}")


# Example usage
hero1 = Superhero("Thor", "Thunder", 95)
hero1.display_info()
hero1.fight()

# Encapsulation example
hero1.set_secret_identity("Odinson")
hero1.reveal_identity()

# Train and show changes
hero1.train()