from cryptography.fernet import Fernet
def load_key():
    file = open("key.key","rb")
    key = file.read()
    file.close()
    return key
'''def create_key():
    key = Fernet.generate_key()
    with open("key.key","wb") as key_file:
        key_file.write(key) 
create_key()'''
key = load_key()
fer = Fernet(key)
def view():
    with open('password.txt','r') as f:
        for line in f:
            data = line.rstrip()
            user,passw = data.split("|")
            print("User :",user,"Password :",fer.decrypt(passw.encode()).decode())

def add():
    name = input("Account name : ")
    pwd = input("Password : ")
    with open('password.txt','a') as f: # file = open('Password.txt','a')   # with open('password.txt','a) as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode()+ "\n")                    # a for append
while True:
    mode = input("Do you like to view the password or add a new password ? (View/Add) or type q to quit ").lower()
    if mode == "q":
        break
    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Enter a valid option ")