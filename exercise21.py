#Programed by : Kalpana
#Roll No. : 31
# Exercise No.:21
#A teacher stores marks of students in a list
# marks=[78,65,89,90,56]
# print all marks,find total marks,find average marks,find lowest marks
marks=[78,65,89,90,56]
print("All marks:",marks) #print all marks
#find total marks
total=0
for i in marks:
    total=total+i
print("Total marks:",total)
#find average marks
number=len(marks)
average=total/number
print("Average Marks: ",average)
#find highest marks
highest=marks[0]
for i in marks:
    if i>highest:
        highest=i
print("Highest Marks : ",highest)
#find lowest marks
lowest=marks[0]
for i in marks:
    if i < lowest :
        lowest=i
print("Lowest marks : ",lowest)

