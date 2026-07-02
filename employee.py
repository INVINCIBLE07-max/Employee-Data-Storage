class Programmer:
    def employee(self, name , language , phone):

        data = (f"\nName : {name}\nLanguage : {language}\nPhone number : {phone}\n\n-----------------------------------")
        
      

        with open("Working_at_Microsoft.txt" , "a") as f:
        
            f.write(data)

n = int(input("Enter the number of employee : "))

shabd = Programmer()

choice = input("Do you want to remove previous content of the file?")

if (choice.lower()=="yes"):

    with open("Working_at_Microsoft.txt" , "w") as f:

        f.write("")


for i in range(1,n+1):

        name = input("Enter name : ")

        language = input("Enter Language : ")

        phone = input("Enter Phone number :")

        while not (phone.isdigit() and len(phone)==10): 
            print("Invalid input\nTry again")
            phone = input("Enter Phone number again: ")

        while not name.isalpha():
            print("Invalid input try again")
            name = input("Please enter name again : ")

        while not language.isalpha():
            print("Invalid input try again")
            language = input("Enter the language again : ")

            
        shabd.employee(name , language , phone)    #this shabd. yk its for self 

u = input ("Do you want to fetch the uploaded content of the file?")   
if (u.lower() == "yes"):
    with open("Working_at_Microsoft.txt" , "r") as f:
       y = f.read()
       print(y)
