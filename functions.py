print("Hello welcome to function")

# Function- is a block of code i.e is a bunch of statements / mini program inside your program
# we can reused functions multiple times by calling 
# Defined once and reused multiple times


#syntax:
'''
syntax

# function defination/decoration
def_function_name():
    # block of code will execute
# function_cell
function_name()

eg

def demo():
    print("hello world")
    
'''

def greet():
    print("Welcome To Our Program")
    
greet()


# ************************************************************************

def addition():
    print(20+40)
    
addition()
addition()

# ***********************************************************

#  to pass dynamic values inside function

# parameters- value which we passed during function declartion/defination
# arguments-Actual values which we pass while function calling

def Sum(a,b):
    print(a+b)
    
Sum(30,40) #70
Sum(100,200)

# ************************************************

def checkEligibility(age):
    if(age>=18):
        print("Congrats.....")
    else:
        print("Sorry")
        
userAge=int(input("Enter Your Age..."))
checkEligibility(userAge)


# ********************************
def UserInfo(userName,userSkill,userAddress):
    print(f"Your Name is {userName}, Your Skill is {userSkill} and your Address is {userAddress}")
    
UserInfo("Nishant","Python","Pune")
UserInfo("ABC","React JS","Pune")
