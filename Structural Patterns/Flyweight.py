# The Flyweight class - stores intrinsic shared state
class Character:
    def __init__(self, symbol, font):
        self.symbol = symbol
        self.font = font  # Intrinsic state

    def render(self, position):
        # Extrinsic state is passed in: position
        print(f"Rendering '{self.symbol}' in font '{self.font}' at position {position}")

# The Flyweight Factory
class CharacterFactory:
    _characters = {}

    @classmethod
    def get_character(cls, symbol, font):
        key = (symbol, font)
        if key not in cls._characters:
            cls._characters[key] = Character(symbol, font)
        return cls._characters[key]

# Client code
document = [
    ("H", "Arial", (0, 0)),
    ("e", "Arial", (1, 0)),
    ("l", "Arial", (2, 0)),
    ("l", "Arial", (3, 0)),
    ("o", "Arial", (4, 0)),
]

for symbol, font, position in document:
    char = CharacterFactory.get_character(symbol, font)
    char.render(position)

# Output:
# Rendering 'H' in font 'Arial' at position (0, 0)
# Rendering 'e' in font 'Arial' at position (1, 0)
# Rendering 'l' in font 'Arial' at position (2, 0)
# Rendering 'l' in font 'Arial' at position (3, 0)
# Rendering 'o' in font 'Arial' at position (4, 0)