#Day2 python primitive data types

#wrong integer error
#print(len(123))

#printing correct character, start from 0. Can dissect string 
#print("hello"[4])

# String
#print("123" + "345")

# Integer = Whole number, no decimal point
#print(123+345)

#lg integer
#print(123_456_789_123_456_789)

# Float = floating point number, has a decimal point
#print(3.14159)

# Boolean = True or False
#print(True)
#print(False)

#TypeError: object of type 'int' has no len()
#len("health")

#checking data type
#print(type("hello"))
#print(type(123))
#print(type(3.14))
#print(type(True))

#int(123) #converting to integer
#print(int("123") + int("345")) #converting string to integer and then adding them together

#Gives error
#print("Number of letters in your name: " + (len(input("Enter your name:"))))

#break it down and figure out type of data
#name_of_the_user = input("Enter your name: ") #taking input from user and storing it in a variable
#length_of_name = len(name_of_the_user)  #calculating the length of the name and storing it in a variable

#print(type("Number of letters in your name: "))
#rint(type(length_of_name))

#print("Number of letters in your name: " + str(len(input("Enter your name:"))))

# print(int(input("My age: ")) + 24)

# print(123 + 456)
# print(7 -3)
# print(3 * 2)
# print(6 / 3)
# print(2 ** 3) #2 to the power of 3
# print(5 // 2) #floor division, gives the quotient without the remainder
# print(5 % 2) #modulo, gives the remainder of the division

#PEMDASLR
#print(3 * 3 + 3 / 3 - 3)

# bmi = 84 / 1.65 ** 2
# print(bmi)

# print(int(bmi))

# print(round(bmi))

# print(round(bmi, 2))

#tip calculator
print("Welcome to the tip calculator.")
bill = float(input("What was the total bill? $"))
tip = int(input("What Percentage tip would you like to give? 10, 12, or 15? "))
people = int(input("how many people to split the bill? "))
bill_with_tip = tip / 100 *bill + bill
print("The total bill with tip is:" + str(round(bill_with_tip, 2)))
bill_per_person = bill_with_tip / people
final_amount = round(bill_per_person, 2)
print(f"each person should pay: ${final_amount}")

