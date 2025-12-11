# a = [1,2,4,5]
# b= a[(len(a))-1::-1]
# print(b)





# b=[]
# b= a[3:0:-1]
# print(b)


### creating own method to sorting array , list 
user = list(input("Enter a list in formate of:"))
user.sort()
print(user)
user2 = []
for a in user:
    if a not in user2:
        user2.append(a)
print(user2)
print(user2[-2])