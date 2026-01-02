# todo:
# Accounting program
# create a dictionary with username and password where username is key and password is value
# create a dictionary with username and bank_balance where username is key and bank_balance is value
# get user ko username and password 
# check if the username exists and the password matches . if yes print login successful else print login failed
# if login is successful, show 2 options, 1. Show user details, 2. Add Balance
# if user choice 1, show user details (username and bank balance)
# if user choice 2, get amount to add from user, add the amount to bank balance and show updated bank balance

# function based, while loop,exception handling

dict1 = {
    "lakhan" : "hehe1",
    "arun"   : "hehe2",
    "bhuwan"  : "hehe3",
    "amrit"   : "hehe4"
}

dict2 = {
    "lakhan" : 5000,
    "arun" : 6000,
    "bhuwan" : 2000,
    "arun"  : 1000
}

get_username = input("enter the username:")
get_password = input("enter the passwerd")

if get_username in dict1 and dict1[get_username] == get_password:
    print("login successfully")
    print("1.show user details")
    print("2.add balance")
    user_choice = int(input("enter the number from (1 and 2):"))
if user_choice == 1:
        print("user details")
        print("username:", get_username)
        print("bankbalance:",dict2[get_username])
elif user_choice == 2:
        amount = int(input("enter the amount:"))
        print("bankbalance:",dict2[get_username])
        dict2[get_username] = dict2[get_username] + amount
        print(dict2[get_username])  
else:
    
    print("login failed")
    

    