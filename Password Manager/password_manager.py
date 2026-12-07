master_pwd = input("Enter your master password : ")
def view():
    with open('password.txt','r') as f:
        for line in f:
            data = line.rstrip()
            user,passw = data.split("|")
            print("User :",user,"Password :",passw)

def add():
    name = input("Account name : ")
    pwd = input("Password : ")
    with open('password.txt','a') as f: # file = open('Password.txt','a')   # with open('password.txt','a) as f:
        f.write(name + "|" + pwd + "\n")                    # a for append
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