#Programed by : Kalpana
#Roll No. : 31
# Exercise No. :17
#store temprature of 7 days in a list and find the highest temprature.
"""temperature=[40,50,45,78,89,20,18]
print(max(temperature))"""
temperature=[40,50,45,78,89,20,18]
highest=temperature[0] #yaha per sbse highest temperature [0] mtlb 40 lenge uske bad condition check krte rahenge then value change hoti jayegi 
for t in temperature:
    if t >highest:
        highest=t
print("Highest Temperature : ",highest)
