from pokemon import Pokemon


pokemon_data = {
    "bulbasaur": {
        "pokemon_id": 1,
        "name": "Bulbasaur",
        "types": ["grass", "poison"],
        "stats": {
            "hp": 45,
            "attack": 49,
            "defense": 49,
            "special_attack": 65,
            "special_defense": 65,
            "speed": 45,
        },
    },
    "ivysaur": {
        "pokemon_id": 2,
        "name": "Ivysaur",
        "types": ["grass", "poison"],
        "stats": {
            "hp": 60,
            "attack": 62,
            "defense": 63,
            "special_attack": 80,
            "special_defense": 80,
            "speed": 60,
        },
    },
    "venusaur": {
        "pokemon_id": 3,
        "name": "Venusaur",
        "types": ["grass", "poison"],
        "stats": {
            "hp": 80,
            "attack": 82,
            "defense": 83,
            "special_attack": 100,
            "special_defense": 100,
            "speed": 80,
        },
    },
    "charmander": {
        "pokemon_id": 4,
        "name": "Charmander",
        "types": ["fire"],
        "stats": {
            "hp": 39,
            "attack": 52,
            "defense": 43,
            "special_attack": 60,
            "special_defense": 50,
            "speed": 65,
        },
    },
    "charmeleon": {
        "pokemon_id": 5,
        "name": "Charmeleon",
        "types": ["fire"],
        "stats": {
            "hp": 58,
            "attack": 64,
            "defense": 58,
            "special_attack": 80,
            "special_defense": 65,
            "speed": 80,
        },
    },
    "charizard": {
        "pokemon_id": 6,
        "name": "Charizard",
        "types": ["fire", "flying"],
        "stats": {
            "hp": 78,
            "attack": 84,
            "defense": 78,
            "special_attack": 109,
            "special_defense": 85,
            "speed": 100,
        },
    },
}

pokedex = {name: Pokemon(**data) for name, data in pokemon_data.items()}
