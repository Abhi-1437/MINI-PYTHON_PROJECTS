from autocomplete.autocomplete import AutocompleteSystem

def run():
    system = AutocompleteSystem()
    system.load_data("data.txt")

    print("Autocomplete System Started (type 'exit' to quit)")

    while True:
        prefix = input("\nEnter prefix: ").strip()

        if prefix.lower() == "exit":
            break

        suggestions = system.get_suggestions(prefix)

        if suggestions:
            print("Suggestions:")
            for s in suggestions:
                print("-", s)
        else:
            print("No suggestions found.")

if __name__ == "__main__":
    run()