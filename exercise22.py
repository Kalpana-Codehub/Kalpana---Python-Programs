#Programed by : Kalpana
#Roll No. : 31
# Exercise No.:22
#Marks of students are stored in a list  
#marks=[78,35,90,40,55]
# print PASS if marks >=40
# print FAIL if marks<=40
# count how many student passed 
marks=[78,35,90,40,55]
pass_count=0
#fail_count=0
for i in marks:
    if i >=40:
        pass_count=pass_count+1
    else:
        print("fail")
        #fail_count=fail_count+1
print("PASS : ",pass_count)
#print("FAIL : ",fail_count)

