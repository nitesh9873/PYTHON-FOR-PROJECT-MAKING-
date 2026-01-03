
# dictionary in python 

info ={
#key:value
#key is something which is fixed means immutable always like strings and tuppeles 
# but to keep simple we will deal with only strings in key here.
"name": "nitesh",
"subject" : ["python", "c++", "java"],  #list
"topics" : ("dict","set"),              #tupples
"age": 35 ,
"is_adult": True,
}
# we will asign the vlue for dictionary  elements and can get data updated value in next command 
# hence proved that dictionary  is mutable an assiging and updating the value is acceptable over here 
print(info["subject"]) 
print(info["age"]) 
print(info["topics"]) 
info["name"]="rupesh"# we are updating hte name whivh is already defined in previously 
# hence it is proofed that is dictionary is muttable
info["surname"]="jha"# surname is added 
print(info)
#null dictionary(sometimes we need to start wth null dictionary and further start with assigning the value )
null_dict={}
null_dict["name"]="richa"
print(null_dict)

#nested dictionary 
student = {
 "name": "prateek bhadana",
 "subjects":{
     "digital":18,
     "discreate":20,
     "oopm": 20,

 }
}
print(student["subjects"]["digital"])
print(student.keys())# it will print the total  name of the key presnet in the dictionary student
#that is name and subjects
print(len(student))# it will print the nuber of keys predent i ngiven dictionary student 
# but note that it will not print  the nested dict keys 
print(student.values())#it will print the values in dictionary 
print(student.get("name"))# it will give the specific value corresponding to specific key  as well 
#up and down both are expect to same output >>>>>>>>prateek bhadana >>>> so where the difference 
print(student["name"])
#print(student.get("name2"))#no error-> none
#print(student["name2"])    # error  when a non present element name2 comes but abive this will give you none irrespective of error
print(student.get("subjects"))

print(student.items()) #it give all the (key,values) pairs as a tuples 
student.update({"city":"delhi"})
print(student) # extra city:delhi get updated 
new_dict = {"branch" : "CSE"}
student.update(new_dict)
print(student)
