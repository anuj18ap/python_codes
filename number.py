print("======================================================")
print("ELECTRICITY BILL SYSTEM")
print("======================================================")

a = input("Custmore Name: ")
b = input("Custmore type: ")
c = int(input("Unit Consumed: "))
d = input("Payment Status: ") 
v= d.upper()
if b == "Residential":
    Energy_charges = 800
else: 
    Energy_charges = 1200
    
Fixed_charges = 50

if v ==  "NO":
   Late_fee = 100
else:
       Late_fee = 0
       
Total_Bills = Energy_charges + Fixed_charges + Late_fee      
   
print()


print("Customore Name: " , a)
print("Total units: " , c)
print("Energy charges:Rs ",Energy_charges)
print("Fixed charges:Rs ",Fixed_charges)
print("Late fees: ",Late_fee)

print("------------------------------------------")
print("Total Bills : " , Total_Bills)
print("---------------------------------------------")
print("Please Pay Your Electricity Bill!")