#Programed by : Kalpana
#Roll No. : 31
# Exercise No. :13
#Create a list of ages . Create two new lists.minor(under 18) and adult (18 and above)
ages=[15,18,20,25,30,10,16]
print(ages)
#empty lists
minor=[]
adult=[]
#check ages
for age in ages:
    if age<18:
        minor.append(age)
    else:
        adult.append(age)
print("Minor (under 18): ",minor)
print("Adult(18 and above): ",adult)