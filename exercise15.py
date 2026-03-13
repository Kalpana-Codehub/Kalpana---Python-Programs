#Programed by : Kalpana
#Roll No. : 31
# Exercise No. :15
#A week's temprature are  stored in a list . FInd how many days were "Hot"(above 35℃)
tempratures=[35,56,20,16,60,40,39]
Hot_days=0
for temp in tempratures:
    if temp>35:
        Hot_days+=1
print("Total Tempratures List : ",tempratures)
print("Number of Hot Days :",Hot_days)