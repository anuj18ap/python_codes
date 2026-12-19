print("------------------------------------------------")
print("Cinema House")
print("------------------------------------------------")

name = input("Enter your name: ")

a = ("1. Pushpa")
b = ("2. Avatar")
c = ("3. Ramayan")
d = ("4. kesariya")
e = ("5. exit")

print(a)
print(b)
print(c)
print(d)

choice = int(input("Enter a movie's name: "))

if choice == 1:
    movie = "Pushpa"
    
elif choice == 2:    
    movie = "Avatar"

elif choice == 3:
    movie = "Ramayan"    
    
elif choice == 4:
    movie = "kesariya"
    
elif choice == 5:
     movie = "exit"     
     
else :
    print ("Invalid choice")                                                                                                                                                                                                                                                                                                                                                                                                                            
    
print("Enter a movie name: ",movie)

m = ("1. 10 am")
n = ("2. 12 am")
o = ("3. 2 pm")
p = ("4. 6 pm")

print (m)
print(n)
print(o)
print(p)

choose = int(input("Enter your timing number: "))

if choose == 1:
    time = 10
    
elif choose == 2:
    time = 12
    
elif choose == 3:
    time = 2
    
elif choose == 4:
    time = 6
    
else:
    print("invalid number")
    
print("Enter your movie's time: ",time)

q = ("1. 200")
r = ("2. 250")
s = ("3. 400")
t = ("4. 500")

print(q)
print(r)
print(s)
print(t)

choose = int(input("Enter your price: "))

if choose == 1:
    price = 200
    
elif choose == 2:
    price = 250
    
elif choose == 3:
    price = 400
    
elif choose == 4:
    price = 500
    
else:
    print("invalid number")
    
print("Enter your movie's price: ",price)

price = 400
qty = 5

amount = qty * price 

if qty >= 5 :
    discount = amount * 20 / 100
    
elif qty >= 3:
    discount = amount * 10 / 100
    
elif qty >= 2 :        
    discount = amount * 5 / 100
    
else :
    discount = 0
    
final_amount =  amount - discount   
         
print ("discount",discount)


print("------------------------------------------------------")
print("Custmore Details")
print("------------------------------------------------------")

tickets = int(input("Enter your tickets: "))


def cinema():
    total = tickets * price 
    print("custmore: ",name)
    print("movie: ",choice)
    print("time: ",time)
    print(" price: ",price)
    print("discount:",discount)
    print("total:",amount)
    print("final amount:",final_amount)
    
cinema()    