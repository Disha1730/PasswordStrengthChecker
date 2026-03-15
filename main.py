import string
import getpass
import sys
import re
from results import print_result
import matplotlib.pyplot as plt


class PasswordStrengthChecker:
    """
    This class checks the strength of a password entered by the user.
    It analyzes the password for character types (lowercase, uppercase, digits, whitespace, special)
    and assigns a score based on the variety of characters used.
    It also provides the option to save the password and its strength to a file.
    """
    
    def __init__(self):
        # Initializes the class with empty password, strength score, and character type counts.
        self.password = None
        self.strength = 0
        self.char_count = {'lowercase': 0, 'uppercase': 0, 'digits': 0, 'whitespace': 0, 'special': 0}

    def get_password(self):
        # Prompts the user to enter their password using getpass for hidden input.
        self.password = getpass.getpass('Enter the password: ')

    def check_length(self):
        # Checks if the password length is between 8 and 32 characters using a regular expression.
        if not re.search(r'^.{8,32}$', self.password):
            print('Password length should be between 8 and 32 characters.')

    def count_characters(self):
        """
        Iterates through each character in the password and increments the count
        for the corresponding character type (lowercase, uppercase, digits, whitespace, special).
        """
        for char in self.password:
            if char in string.ascii_lowercase:
                self.char_count['lowercase'] += 1
            elif char in string.ascii_uppercase:
                self.char_count['uppercase'] += 1
            elif char in string.digits:
                self.char_count['digits'] += 1
            elif char == ' ':
                self.char_count['whitespace'] += 1
            else:
                self.char_count['special'] += 1

    def determine_strength(self):
        # Checks if the password contains at least one lowercase, uppercase, digit, whitespace, and special character.
        # If the password contains at least one of each character type, the strength is incremented by 1.
        for value in self.char_count.values():
            if value >= 1:
                self.strength += 1

    def save_to_file(self, remarks):
        # Opens the password_strength.txt file in append mode and writes the password, strength, and remarks to the file.
        try:
            with open('password_strength.txt', 'a') as file:
                file.write(f'Password: {self.password}\n')
                file.write(f'Score: {self.strength}/5\n')
                file.write(f'Remarks: {remarks}\n')
                file.write('----------------------------------\n')
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)

    def plot_character_distribution(self):
        # Plots a pie chart of the character distribution in the password
        labels = [key.capitalize() for key in self.char_count.keys()]
        counts = list(self.char_count.values())

        plt.figure(figsize=(8, 8))  # Adjust figure size for pie chart
        plt.pie(counts, labels=labels, autopct="%1.1f%%", startangle=90, colors=['skyblue', 'lightgreen', 'lightsalmon', 'lightcoral', 'lightgray'])
        plt.title('Character Distribution in Password', fontsize=16)
        plt.axis('equal')  # Equal aspect ratio for a circular pie chart
        plt.legend(loc='upper right', bbox_to_anchor=(1.05, 1))  # Adjust legend position
        plt.show()

    def check_pwd(self):
        # Checks if the password is valid
        self.get_password()
        self.check_length()
        self.count_characters()
        self.determine_strength()
        print_result(self)
        self.plot_character_distribution()


    


def main():
    # Main function
    print('===== Welcome to Password Strength Checker =====')
    checker = PasswordStrengthChecker()
    while True:
        checker.check_pwd()
        choice = input('Do you want to check another password\'s strength (y/n) : ')
        if choice.lower() != 'y':
            print('Exiting...')
            break


if __name__ == '__main__':
    main()
