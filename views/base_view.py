"""Base view"""


class BaseView:
    """Base view for all views."""

    def _ask_not_empty(self, question):
        """Ask a question until the user gives a non-empty answer."""
        answer = input(question)
        while not answer:
            print("This field cannot be empty.")
            answer = input(question)
        return answer

    def _ask_for_number(self, question, minimum=0, maximum=None):
        """Ask a question until the user gives a non-empty number."""
        while True:
            try:
                number = int(self._ask_not_empty(question))
            except ValueError:
                print("Please enter a number.")
                continue
            if minimum <= number and (maximum is None or number <= maximum):
                return number
            print("Invalid number.")

    def show_invalid_choice(self):
        """Display error message if the input is wrong."""
        print("Invalid option, please try again.")

    def blank(self):
        """Blank line"""
        print("")

    def return_to_menu(self):
        """Display return to menu option."""
        print("0. Return to menu")
        self.blank()

    def press_enter_to_exit(self):
        """Input to exit from current display."""
        input("Press [enter] to exit")
        self.blank()
