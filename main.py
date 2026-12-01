from database import pokedex


def view_all_pokemon():
    print("\n==============================\n")
    print("All Pokemon in the Pokedex")
    for pokemon in pokedex.values():
        pokemon.show_details()
    print("\n==============================\n")

def filter_by_type():
    print("\n==============================\n")
    pokemon_type = input("Enter type to see: ").strip().lower()
    found = False
    for pokemon in pokedex.values():
        if pokemon_type in pokemon.types:
            pokemon.show_details()
            found = True
    if not found:
        print(f"No Pokemon found with type '{pokemon_type}'.")
    print("\n==============================\n")


def menu():
    print("==============================")
    print("    Welcome to the Pokedex!")
    print("==============================\n")
    while True:
        print("1. View All Pokemon")
        print("2. Search Pokemon")
        print("3. Filter By type")
        print("4. Exit")
        try:
            choice = input("\nEnter your choice: ")

            match choice:
                case "1":
                    view_all_pokemon()
                case "2":
                    pokemon = input("Enter the name of the Pokemon: ").lower()
                    if pokemon in pokedex:
                        pokedex[pokemon].show_details()
                    else:
                        print(f"{pokemon} not found in the Pokedex.")
                case "3":
                    filter_by_type()
                case "4":
                    print("Exiting the Pokedex. Goodbye!\n")
                    break
                case _:
                    print("Invalid choice. Please try again.\n")

        except KeyboardInterrupt:
            print("\nInterrupted by user. Exiting...\n")
            break


# Main
if __name__ == "__main__":
    menu()
