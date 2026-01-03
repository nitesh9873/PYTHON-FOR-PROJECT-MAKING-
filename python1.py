# this is called caentation property of string in python 
str1 ="nitesh"
str2="jha"
str3 = "this is  \n LAXMI NARAIN  COLLEGE OF TECHNOLOGY"# this is for line breaking . \t ..>> for tab space in between words
print (str1 + " "+ str2)
print (str3)



print(len(str2))#jha include 3 character.
print(str2[2])# secind(2nd) index of str2 that is a in JHA
# it help to acess the charactrter in string 
 # it can be subsituted by us 



# slicing in python (of positive index )
# it will include every character and evry character will be counted over here even it is gap as well
str5="lets have some fun "
print(str5[0:5])# it will not include 5 or say ohter part of the bracket 
print(str5[0:6])
print(str5[:6])# it will asume from indexing 0 and continued till 6 
print(str5[6:])# it will assume from 6 to last indexing of the given string 
# or you can say it will go till the length if string .
# slicing in python (of negative  index )
# it is  useful when we need to calcute length or say start indexing from last elment from the given string 
# everything will remain same irresepctive of the fact that it will go in negative indexing 
# and here also the elemet at second part of index will not appear over here like str[-2:-4] so str[-4] will not included over here 
 # A  p   p    l    e
 #-5 -4 -3  -2      -1
 # str="Apple"
 # str[-3:-1] is "pl "


# string function
# each function have there own work and it helps to do that
# str.endswith("er")
# str.capitalize()
# str.replace(old,new)
# str.find(word)
# str.count(" nitesh")
str6="namaskaram , how are you!"
print(str6.endswith("er"))# check whether it end with "er" or not and give answer in true and false 
print(str6.capitalize())
print(str6.replace("namaskaram"," hello "))



# conditional statement 
# we can use any time the if statement  but elif will be only checked when  the if ststement above  elif  get falsed .
# and else condition will be applied only all if and elif stament gone wrong and it will be executed at last 
str7=" i am codbr"
if(str7.endswith("er")):
    print(" yes it have atleast one vowel")
elif(str7.endswith("br")):
    print("it may not have any vowel")
else:
    print(" as we know word have only 2 character . so maybe it is not word anymore")
    # alwasy make sure to have 4 spaces or say tab at the starting of print stament just after if else or elif statment 
    # this is called indentation in pyhthon which is nothing but spacing in python just like other python dont use brackets to have conditionla stemet so spacing is importat over here 



# nesting 
# mens to use conditionla under some cinditionals 
age=109
if(age>=18):
    if(age>80):
        print("can not drive ")
    else:
        print("can drive")   



