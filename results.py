import pandas as pd

# This function prints the password strength analysis results.
def print_result(self):
    remarks = ""
    # Assigns remarks based on the strength score (1-5)
    if self.strength == 1:
        remarks = ('That\'s a very bad password.'
                   ' Change it as soon as possible.')
    elif self.strength == 2:
        remarks = ('That\'s a weak password.'
                 ' You should consider using a tougher password.')
    elif self.strength == 3:
        remarks = 'Your password is okay, but it can be improved.'
    elif self.strength == 4:
        remarks = ('Your password is hard to guess.'
                   ' But you could make it even more secure.')
    elif self.strength == 5:
        remarks = ('Now that\'s one hell of a strong password!!!'
                   ' Hackers don\'t have a chance guessing that password!')
    # Prepare data for a DataFrame showing character counts
    data = {'Character': [], 'Count': []}
    for key, value in self.char_count.items():
        data['Character'].append(key.capitalize())
        data['Count'].append(value)

    df = pd.DataFrame(data)
    print("Your password character count:")
    print(df.to_string(index=False)) # Suppress row index in output
    print(f'Password Score: {self.strength}') 
    print(f'Remarks: {remarks}')

    self.save_to_file(remarks) # Function saves remarks to a file
