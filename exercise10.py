#Programed by : Kalpana
#Roll No. : 31
# Exercise No. :10
#Give a list of 10 students marks. count how many student scored above 40 .
marks=[16,32,48,64,35,96,60,80,20,98]
count=0
for score in marks:
    if score> 40:
        count+=1
print("Above 40 marks in total Students: ",count)