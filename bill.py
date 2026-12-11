print("===========================================")
print("Martinoz's Pizza")
print("===========================================")

name=input("Custmore Name: ")
number=int(input("Mobile No: "))

a = ("1. 7 cheese pizza - 250")
b = ("2. Tandoori Paneer - 300")
c = ("3. Paneer Makhani - 350")
d = ("4. Margeritta Pizza - 400")

choice =int(input("Select your pizza: "))

if choice == 1:
    food = "7 cheese pizza"
    price = 250
    
elif choice == 2:
    food = "Tandoori Paneer"
    price = 300
    
elif choice == 3:
    food = "paneer Makhani"
    price = 350
    
elif choice == 4:
    food = "Margeritta Pizza"
    price = 400
    
else:
     print("Invalid choice ")  
     
print("Food name: ", food)     
print("food price: ",price)                   

quantity=int(input("food quantity: "))

def food():
    total = quantity * price
     
    print("food quantity: ",quantity)
    print("food price: ",price)
    print("Total amount: ",total)
    print("Thanks for visit ")
    
food()    