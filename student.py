name = input("Student Name")
a = int(input("English Marks"))
b = int(input("Maths Marks"))
c = int(input("Computer Marks"))
 
Total = a + b + c
d = Total*100/300
if d <= 30:
    pass
else:
    fail
print("Student Name", name)
print("Total Marks", Total)  
print("Percentage", d) 

if d >= 30:
    print("pass")
else:
    print("fail")