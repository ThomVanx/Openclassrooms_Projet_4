"""Main Menu View"""
from views.base_view import BaseView


class MainMenuView(BaseView):
    """Display the application main menu."""

    def ask_choice(self):
        """Display the main menu choices and ask for choice."""
        print("--- MAIN MENU ---")
        print("1. Add player")
        print("2. List players")
        print("3. Change player info")
        print("4. Remove player")
        print("5. Create tournament")
        print("6. Show tournaments")
        print("7. Select tournament")
        print("8. Reports")
        print("0. Quit")
        print("")
        return self._ask_for_number("Select an option: ", 0, 8)
