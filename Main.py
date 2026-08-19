import json
import random
import string
from pathlib import Path


class Bank:
    database = 'data.json'
    dummydata=[]

    try:
        if Path(database).exists():

            with open(database) as fs:
                dummydata = json.loads(fs.read())
        else:
            print("NO SUCH FILE EXITS")
    except Exception as err:
        print(f"EXCPTION OCCURED{err}")


    @staticmethod
    def __update():
        with open(Bank.database,'w') as fs:
            fs.write(json.dumps(Bank.dummydata))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        spchar= random.choices("!@#$%^&*",k=1)
        id = alpha+num+spchar
        random.shuffle(id)
        return "".join(id)



    def Createaccount(self):
        info ={  #yeh dictionary me hai
            "name":input("Tell me your name :- "),
            "age" :int(input("Tell me your age :- ")),
            "email":input("Tell me your email :- "),
            "pin":int(input("Tell me your 4number pin")),
            "accountno.":Bank.__accountgenerate(),
            "balance":0
            
        }

        if info['age']<18 or len(str(info['pin']))!=4:
            print("Sorry you cannot create your account")
        else:
            print("Account has been created successfully")
            for i in info:
                print(f"{i}:{info[i]}")
            print("please note down your account number")

            Bank.dummydata.append(info)
        
            Bank.__update()




    def Depositmoney(self):
        accnumber = input("please tell your account number")
        pin = int(input("pls tell your pin "))

        userdata= [i for i in Bank.dummydata if i['accountno.']== accnumber and i['pin'] == pin ]


        if userdata == False:

            print("sorry no data found")

        else:
            amount = int(input("HOW MUCH YOU WNAT TO DEPOSIT "))

            if amount>10000 or amount<0 :
                print("sorry the amount is not as per rules ")

            else:
                userdata[0]['balance'] += amount 
                Bank.__update()
                print("Amount deposited successfully")


    
    def Withdrawmoney(self):
        accnumber = input("please tell your account number")
        pin = int(input("pls tell your pin "))

        userdata= [i for i in Bank.dummydata if i['accountno.']== accnumber and i['pin'] == pin ]

        print(userdata)
        if userdata == False:

            print("sorry no data found")

        else:
            amount = int(input("HOW MUCH YOU WNAT TO wITHDRAW "))

            if userdata[0]['balance']< amount:
                print("sorry You dont have info money ")

            else:
               
                userdata[0]['balance'] -= amount 
                Bank.__update()
                print("Amount Withdraw successfully")
 
    def showdetails(self):

        accnumber = input("please tell your account number ")
        pin = int(input("please tell your pin aswell "))

        userdata = [i for i in Bank.dummydata if i['accountno.'] == accnumber and i['pin'] == pin]
        print(userdata)
        print("your information are \n\n\n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")



    def updatedetails(self):
        accnumber = input("please tell your account number ")
        pin = int(input("please tell your pin aswell "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("no such user found ")
        
        else:
            print("you cannot change the age, account number, balance")

            print("Fill the details for change or leave it empty if no change")

            newdata = {
                "name": input("please tell new name or press enter : "),
                "email":input("please tell your new Email or press enter to skip :"),
                "pin": input("enter new Pin or press enter to skip: ")
            }

            if newdata["name"] == "":
                newdata["name"] = userdata[0]['name']
            if newdata["email"] == "":
                newdata["email"] = userdata[0]['email']
            if newdata["pin"] == "":
                newdata["pin"] = userdata[0]['pin']
            
            newdata['age'] = userdata[0]['age']

            newdata['accountNo.'] = userdata[0]['accountNo.']
            newdata['balance'] = userdata[0]['balance']
            
            if type(newdata['pin']) == str:
                newdata['pin'] = int(newdata['pin'])
            

            for i in newdata:
                 if newdata[i] == userdata[0][i]:
                     continue
                 else:  #yaha change hoga
                     userdata[0][i] = newdata[i]

            Bank.__update()
            print("details updated successfully")


    def Delete(self):
        accnumber = input("please tell your account number ")
        pin = int(input("please tell your pin aswell "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("sorry no such data exist ")
        else:
            check = input("press y if you actually want to delete the account or press n")
            if check == 'n' or check == "N":
                print("bypassed")
            else:
                index = Bank.dummydata.index(userdata[0])
                Bank.dummydata.pop(index)
                print("account deleted successfully ")
                Bank.__update()


# ///////////
user = Bank()
# /////////////
print("PRESS 1 FOR CREATING AN ACCOUNT")
print("PRESS 2 FOR DEPOSITING THE MONEY IN THE BANK")
print("PRESS 3 FOR WITHDRAWING THE MONEY")
print("PRESS 4 FOR SHOW DETAILS")
print("PRESS 5 UPDATING THE DETAILS")
print("PRESS 6 DELETING YOUR ACCOUNT")


check=int(input("Tell Your Response :-  "))

if check == 1:
    user.Createaccount()

if check ==2:
    user.Depositmoney()

if check ==3:
    user.Withdrawmoney()

if check == 4:
    user.showdetails()


if check == 5:
    user.updatedetails()

if check == 6:
    user.Delete()


    