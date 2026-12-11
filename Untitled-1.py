# def k(a,b):
#     return a+b

# print(k(10,15))


# d = lambda a,b: a+b
# print(d(10,15))


# def fun(n):
#     print(n,"value n")
#     return lambda a,v : a * n + v

# myfun1 = fun(2)
# myfun2 = fun(3)

# print(myfun1(11,5)) 
# print(myfun2(11,4))

# words = ["apple", "pie", "banana", "cherry"]
# sorted_words = sorted(words, key=lambda x: len(x))
# print(sorted_words)


# listt = ["kuldip","hinkal","prinsi","viren"]
# sor = sorted(listt,key= lambda x: len(x))
# print(sor)


# gg =[6,1,9,4,0,4]
# sorr = sorted(gg)
# print(sorr)


# for x in listt:
#     print(len(x))


# k ="kuldip" #kuldip h viren l

name = input("Enter a name: ")
if len(name) < 5:
    print("lower words:")
else:
    print("Higher words:")

print("Total letters: ",len(name))


        
