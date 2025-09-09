import instaloader
from target import get_user


L = instaloader.Instaloader()

username = input('Enter username :')
password = input('Enter password :')
L.login(username, password)
try:
    if not L.context.is_logged_in:
        L.context.log("Session file does not contain valid session, so login is required.")
        L.context.log_out()
        L.context.log_in(username, password) 
except FileNotFoundError:  
    L.context.log("Session file does not exist, login is required.")
    L.context.log_in(username, password)  


if L.context.is_logged_in:
    print("Login was successful.")
else:
    print("Login failed.")

num = int(input('Enter number of accounts : '))


# target = ['x','z'] 
followers_count = {}

for accounts in get_user(num):
    profiles = instaloader.Profile.from_username(L.context, accounts)
    followers_count[accounts] = profiles.followers


sorted_accounts = sorted(followers_count.items(), key=lambda x: x[1], reverse=True)


for account, followers in sorted_accounts:
    print(f"Username: {account}, Followers: {followers}")