def signup(username,password):
    message = username + "account is ready"
    return message
username = input("enter account name:")
password = input ("enter account password")

print (signup(username,password))