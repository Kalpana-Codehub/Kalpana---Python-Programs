#Programed by : Kalpana
#Roll No. : 31
# Exercise No. :7
#Ask a user for a fruit name . Check if it exist in your fruit_basket list using in the keyword.
fruit_basket=["Apple","Mango","Guava","Pineapple","Grapes"]
fruit=input("Enter the fruit name :")
if fruit in fruit_basket:
    print("Fruit is in fruit_basket")
else:
    print("Fruit is not in fruit_basket")