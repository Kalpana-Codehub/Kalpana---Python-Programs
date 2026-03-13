#Programed by : Kalpana
#Roll No. : 31
# Exercise No. :11
#Take a list like [-5,3,-2,8] Create a new list where all negatie numbers are converted to positive.
list=[-5,3,-2,8]
new_list=[]
for i in list:
    new_list.append(abs(i))
print(new_list)