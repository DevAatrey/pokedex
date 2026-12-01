class Pokemon:
    def __init__(self, pokemon_id, name, types, stats):
        self.pokemon_id = pokemon_id
        self.name = name
        self.types = types.copy()
        self.stats = stats.copy()

    # Show Pokemon Method
    def show_details(self):
        print("\n==============================\n")
        print(f"Pokemon ID: {self.pokemon_id}")
        print(f"Name: {self.name}")
        print(f"Types: {', '.join(self.types).title()}")
        print("Stats:")
        for stat, value in self.stats.items():
            print(f"  {stat}: {value}")
        print("\n==============================\n")
