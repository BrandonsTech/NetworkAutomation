spam = ['apples', 'cats', 'stuff', 'take', 'butter', 'commands']

def comma_code(given_list):
    if given_list == '':
        return ''
    elif len(given_list) == 1:
        print(f'{given_list[0]}')
    elif len(given_list) == 2:
        print(f'{given_list[0]} and {given_list[1]}')
    else:
        print(f'{', '.join(given_list[:-1])} and {given_list[-1]}')

comma_code(spam)