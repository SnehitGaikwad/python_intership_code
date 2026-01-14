# Control Statement- controlling the statements- Decision making power

# Conditional Statements- check conditions( True / False ) and return output 



# ternary operator-   "output If True" if condition else "output is false"

# if
# if else
# if elif else
# match-case  ---switch case

# Looping statements
# In python -- for in and while only

##########################################################################

# if statement- check one condition at a time

# if(condition):
 
   #block of code

# number=int(input("Enter A Nummber.... To check given no. is even or odd"))
# if(number%2==0):
#     print("even No =",number)
# if(number%2!=0):
#     print("odd No",number)
    
    
#  example 2nd 

# age=float(input("Enter Your Age"))
# if(age>=18):
#     print("Your Are Eligible For Voting...")
    
# if(age<18):
#     print("sorry are Not Eligible For Voting...")
    
# *************************************************************  
#     Que
#  take a shopping amount from user as a input
# and if shop_amt>=20000
# disc=20%
# else disc=0

# Print All the details

# shop_amt=int(input("Enter shopping Amount.."))
# disc=0

# if(shop_amt>=20000):
#     disc=10

# if(shop_amt<20000):
#     disc=0

# disc_amt=shop_amt*disc/100
# net_Total=shop_amt-disc_amt

# print(f"Your shopping Amount Is{shop_amt} \n")
# print(f"You Got A {disc}% \n")
# print(f"Your Discount Amt is {disc_amt} \n" )

# print(f"Net Total Is {net_Total}")

# **************************************************

# if else-used to check 2 condition at a same time 

# if(condition):
    #block of code
# else:
    #block of code

# if(True):
#     print("Hello....dear")
# else:
#     print("Bye bye")


# Example of if , else

# age=int(input("Enter Your age"))
# if(age>=18):
#     print("Congrats...")
# else:
#     print("Sorry u are not 18+")

# **********************************

# Ex.2

# no=int(input("Enter A no."))
# if(no%2==0):
#     print("Even No")
# else:
#     print("Odd No")
    
# **************************

# score1=int(input("Enter score 1..."))
# score2=int(input("Enter score 2..."))
# score3=int(input("Enter score 3..."))
# score4=int(input("Enter score 4..."))
# score5=int(input("Enter score 5..."))
# score6=int(input("Enter score 6..."))
# if(score1>=35 and score2>=35 and score3>=35 and score4>=35 and score5>=35 and score6>=35):
#     # print("Pass...")
    
# per=((score1+score2+score3+score4+score5+score6)/600)*100
# print(per)

# if(per>=75):
#     print("You got a distinction",per)
# else:
#     print("Fail")

# **************************
# if elif else-- To check 2 or more conditions at a same time 

# if(condition):
#     block of code 
# elif(Conditon):
#     block of code 
# elif(Condition):
#     block of code 
# else:
#     block of code 

# a=int(input("Enter No 1:"))
# b=int(input("Enter No 2:"))
# c=int(input("Enter No 3:"))

# if(a>=b and a>=c):
#     print("A is Larger No",a)
# elif(b>=a and b>=c):
#     print("B is Larger No ",b)
# else:
#     print("C is Larger No",c)
    
    
    
# ******************************
# Ex.
# shop_amt -take input from user
# shop_amt>=10000 and <20000  = disc=20

# shop_amt>=20000 and <30000= 30%
# shop_amt>=30000 and <40000=40

# shop_amt>=40000=50%

# else
#     disc=0


# hint-
# disc_amt=shop_amt*disc/100
# net_Total=shop_amt-disc_amt

# Ans

shop_amt=int(input("Enter A Shopping Amount"))
disc=0
if(shop_amt>=10000 and shop_amt<20000):
    disc=20
elif(shop_amt>=20000 and shop_amt<30000):
    disc=30
elif(shop_amt>=30000 and shop_amt<40000):
    disc=40
elif(shop_amt>=40000):
    disc=50
else:
    disc=0



disc_amt=shop_amt*disc/100
net_Total=shop_amt-disc_amt

print(f"Your Shopping Amount Is {shop_amt} \n")
print(f"You Got A {disc}% \n")
print(f"Your Discount Amt is {disc_amt}")

print(f"Net Total Is {net_Total}")


