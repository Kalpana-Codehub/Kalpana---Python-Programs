#Programed by : Kalpana
#Roll No. : 31
# Exercise No. :20
#A cricket player scored runs in 6 matches
#Example [45,60,10,80,55,90]
#find total runs and highest score 
score=[45,60,10,80,55,90]
total=0
for i in score:
    total=total+i
print(total)
highest=score[0]
for num in score:
    if num > highest:
        highest=num
print("Highest Score: ",highest)