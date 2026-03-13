#Programed by : Kalpana
#Roll No. : 31
# Exercise No.:19
#A teacher stored attendence of student in a list (1=present, 0=absent)
# Example=[1,1,0,1,0,1,1]
#write a program to count total present ,total absent ,print attendence percantage 
attendance=[1,1,0,1,0,1,1]
present=0
absent=0
for i in attendance:
    if i==1:
        present=present+1
    else:
        absent=absent+1
print("Total present student :",present)
print("Total absent student : ",absent)
total_days=len(attendance)
percentage=round((present/total_days)*100,2)
print("Attendance Percentage : ",percentage)
