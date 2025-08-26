class Superhero:
    """Base class representing a superhero with common attributes and methods"""
    
    def __init__(self, name, real_name, power_level=50, health=100):
        """Constructor to initialize a superhero"""
        self.name = name
        self.real_name = real_name
        self.__power_level = power_level  # Private attribute (encapsulation)
        self.health = health
        self.is_alive = True
        self._secret_identity = True  # Protected attribute
    
    def introduce(self):
        """Public method to introduce the superhero"""
        return f"I am {self.name}! Defender of justice!"
    
    def use_power(self):
        """Base method for using powers - will be overridden by subclasses"""
        return f"{self.name} uses their mysterious powers!"
    
    def take_damage(self, damage):
        """Method to handle taking damage"""
        self.health -= damage
        if self.health <= 0:
            self.health = 0
            self.is_alive = False
            return f"{self.name} has been defeated!"
        return f"{self.name} takes {damage} damage! Health: {self.health}"
    
    def heal(self, amount):
        """Method to heal the superhero"""
        self.health = min(100, self.health + amount)
        return f"{self.name} heals for {amount}! Health: {self.health}"
    
    def get_power_level(self):
        """Getter method for private power_level attribute"""
        return self.__power_level
    
    def set_power_level(self, level):
        """Setter method for private power_level attribute"""
        if 0 <= level <= 100:
            self.__power_level = level
        else:
            raise ValueError("Power level must be between 0 and 100!")
    
    def reveal_identity(self):
        """Method to reveal secret identity"""
        self._secret_identity = False
        return f"{self.name}'s real name is {self.real_name}!"


class FlightHero(Superhero):
    """Superhero class with flight abilities - demonstrates inheritance"""
    
    def __init__(self, name, real_name, power_level=60, flight_speed=100):
        """Constructor that extends the base class"""
        super().__init__(name, real_name, power_level)  # Call parent constructor
        self.flight_speed = flight_speed
        self.is_flying = False
    
    def use_power(self):
        """Override parent method - demonstrates polymorphism"""
        return f"{self.name} soars through the sky at {self.flight_speed} mph!"
    
    def take_flight(self):
        """Unique method for flight heroes"""
        self.is_flying = True
        return f"{self.name} takes to the skies!"
    
    def land(self):
        """Method to land"""
        self.is_flying = False
        return f"{self.name} lands gracefully!"


class TechHero(Superhero):
    """Superhero class with technology-based powers"""
    
    def __init__(self, name, real_name, power_level=55, tech_level=75):
        """Constructor for tech-based heroes"""
        super().__init__(name, real_name, power_level)
        self.tech_level = tech_level
        self.gadgets = []
    
    def use_power(self):
        """Override parent method with tech-based powers"""
        return f"{self.name} activates high-tech gadgets! Tech level: {self.tech_level}"
    
    def add_gadget(self, gadget):
        """Method to add new gadgets"""
        self.gadgets.append(gadget)
        return f"{self.name} equipped {gadget}!"
    
    def use_gadget(self, gadget):
        """Method to use a specific gadget"""
        if gadget in self.gadgets:
            return f"{self.name} uses {gadget} with devastating effect!"
        return f"{self.name} doesn't have {gadget}!"


class MysticHero(Superhero):
    """Superhero class with magical/mystic powers"""
    
    def __init__(self, name, real_name, power_level=70, mana=50):
        """Constructor for mystic heroes"""
        super().__init__(name, real_name, power_level)
        self.mana = mana
        self.spells = ["Energy Blast", "Shield", "Teleport"]
    
    def use_power(self):
        """Override parent method with mystical powers"""
        if self.mana >= 10:
            self.mana -= 10
            return f"{self.name} channels mystical forces! Mana remaining: {self.mana}"
        return f"{self.name} is out of mana!"
    
    def cast_spell(self, spell):
        """Method to cast specific spells"""
        if spell in self.spells and self.mana >= 15:
            self.mana -= 15
            return f"{self.name} casts {spell}! Magical energy crackles!"
        return f"{self.name} cannot cast {spell} - insufficient mana or unknown spell!"
    
    def meditate(self):
        """Method to restore mana"""
        self.mana = min(100, self.mana + 25)
        return f"{self.name} meditates and restores mana to {self.mana}"


# Demo function to showcase all the classes and concepts
def superhero_demo():
    """Demonstrate the superhero class hierarchy"""
    print("🦸‍♂️ SUPERHERO CLASS DEMONSTRATION 🦸‍♀️")
    print("=" * 50)
    
    # Create different types of heroes
    heroes = [
        FlightHero("Sky Guardian", "Sarah Johnson", 65, 150),
        TechHero("Iron Logic", "Dr. Marcus Tech", 60, 85),
        MysticHero("Arcane Master", "Elena Mystique", 75, 80)
    ]
    
    print("\n🌟 HERO INTRODUCTIONS:")
    for hero in heroes:
        print(f"  {hero.introduce()}")
        print(f"    Power Level: {hero.get_power_level()}")
        print(f"    Health: {hero.health}")
    
    print("\n⚡ DEMONSTRATING POLYMORPHISM (same method, different behavior):")
    for hero in heroes:
        print(f"  {hero.use_power()}")
    
    print("\n🔧 UNIQUE ABILITIES:")
    # Flight Hero abilities
    print(f"  {heroes[0].take_flight()}")
    
    # Tech Hero abilities
    print(f"  {heroes[1].add_gadget('Plasma Cannon')}")
    print(f"  {heroes[1].use_gadget('Plasma Cannon')}")
    
    # Mystic Hero abilities
    print(f"  {heroes[2].cast_spell('Energy Blast')}")
    print(f"  {heroes[2].meditate()}")
    
    print("\n🥊 BATTLE SIMULATION:")
    print(f"  {heroes[0].take_damage(30)}")
    print(f"  {heroes[0].heal(20)}")
    
    print("\n🎭 ENCAPSULATION DEMO:")
    try:
        heroes[0].set_power_level(85)
        print(f"  {heroes[0].name}'s power level updated to: {heroes[0].get_power_level()}")
    except ValueError as e:
        print(f"  Error: {e}")
    
    print(f"  {heroes[0].reveal_identity()}")


# Run the demonstration
if __name__ == "__main__":
    superhero_demo()