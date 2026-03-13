#Programed by : Kalpana
#Roll No. : 31
# Exercise No.:23
#A cricket player scored runs in 6 matches
#runs=[45,60,10,80,55,90]
#find total runs,find highest score , count how many matches player scored more than 50 runs 
runs=[45,60,10,80,55,90]
#find total runs
total=0
for i in runs:
    total=total+i 
print("Total runs : ",total)
#find highest score
highest=runs[0]
for i in runs:
    if i > highest:
        print("Highest Score :",highest)
#count how many matches player scored more than 50 runs
count=0
for i in runs:
    if i >50:
        count=count+1
print("Total students : ",count)

