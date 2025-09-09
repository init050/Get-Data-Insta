




def get_user(num):

    names = []
    for i in range(num):
        name = input(f'Enter username {i+1}: ')
        names.append(name)
    return names