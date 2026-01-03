#list in python 
# it can store the element of diferent types as well .
list= [2,1,4]
print(list[0])
print(list)
print(list.append(5))# it wll give output as none bcz it only add 5 in that step it  will not update in same step as  stribg operation used to do 
print(list)
print(list.sort()) # it will givre none as a output as it will do nothing in this step it will silently add but not upodate in same step and not give outputa as well
# so to show the updated list we need to do that in next step
print(list)
# similarly there as various method in the case of list as well 
# like list.append list.sort list.sort(reverse=true)  list.reverse list.insert(index,element ) list.pop() .................
 
str8= print(list.sort(reverse=True))# it will show error in each time show to remove this problem we need to store them in some variable and then call that variable
# it have not solve our problem !!!!!!!!!!!!!!!! none is visible in each step .
print(str8)
print(list)
# slicing in python 
# same rule as slicing in string 
print(list[1:3])
list.pop(2)
print(list)
# list is mutable means chamges can be done and updated valur can be grabed easily 
# unlike string  where  it can not be updated like str[5]= " nitesh" so it is fix .in next step if you call for str[5] it give error because you assign  a new value then in string 
# but in list if you assuign a new value and then call for list it gives you uodated value  thats why it is called immutable  and lsit is called mutable.


########33 tuples in  python  
# it is same as string >>>>>>not mutable means assigning value externally is not alloweed 
tuple=(5,6,8)
print(tuple[0])
print(tuple[1])
tup=(1,)# comma is just there  to make sure python take it as a tupple but not as  a solo integer
print(type(tup))
# it coinsidered it as a class of tupple now what if i removed comma from there is 
tup=(1)
print(type(tup))