"""Main Menu View"""


class MainMenuView:
    """Display the application main menu."""

    def ask_choice(self):
        """Display the main menu choices and ask for choice."""
        print("1. Add player")
        print("2. List players")
        print("3. Change player info")
        print("4. Remove player")
        print("5. Create tournament")
        print("6. Show tournaments")
        print("0. Quit")
        return input("Select an option: ")

    def show_invalid_choice(self):
        """Display error message if the input is wrong."""
        print("Invalid option, please try again.")
