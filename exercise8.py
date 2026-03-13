#Programed by : Kalpana
#Roll No. : 31
# Exercise No. :8
# Give a list of numbers 1-20, create a new list that contains only the even numbers.
#for num in range(1,21):
#   if num%2==0:
#       print(num)

num_list=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
even_list=[]
for i in num_list:
    if (i%2==0):
        even_list.append(i)
print(even_list)
        