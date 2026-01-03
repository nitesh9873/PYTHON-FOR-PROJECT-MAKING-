# functions
def calc_sum(a,b):
    sum=a+b
    print(sum)
    return sum 
calc_sum(7,8)
# average of three number 
def cal_average(a,b,c):#parameter
    average=(a+b+c)/3
    print(average)
    return average
cal_average(3,3,3)#argument
def cal_prod(a,b=1):
    prod=a*b
    print(prod)
    return prod 
cal_prod(1)
#it will show error if no paramter is passed to outcome this problem we need default arguments in parmeter put some value by default
#wap to print the length of a list(list is paramter)
cities=["delhi","mumbai","banglore","pune","chhenai","noida","gurugram"]
heroes=["arjun","abhimanyu","bhism","karn","dorancharya"]
def print_len(list):
    print(len(list)) 

print_len(cities)
print_len(heroes)
print(heroes[0],end=" ")
print(heroes[1],end=" ")# print is also a function in which end is for next line by default (end=\n) here what we did is make end equal to space 
#factorial functions
n=5
fact=1
for i in range(1,n+1):
    fact *=i
    print(fact)

def converter(USD):
       INR=USD*83 
       print( USD, "USD"," is ",INR)
       return INR

converter(8)