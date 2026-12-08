celcious=int(input("enter temperature\t"))
farenhet=celcious*9/5+32
result=farenhet
print(result)


a=int(input("enter value \n"))
if (a%2==0 and a>0):
    print("number is even and positive ")
elif(a%2!=0 and a>0):
    print("number is odd and positive")
elif(a%2==0 and a<0): 
    print("number is even and negative")
elif(a%2!=0 and a<0):
    print("number is odd an negative")
else:
    print("invalid number")




marks=int(input("enter the marks"))
if marks>=90:
    print("A grade")
elif marks>=80 and marks <90 :
    print("B grade")
elif marks>=70 and marks <80 :
    print("C grade")
else:
    print("F grade")


A=int(input("enter A value\t"))
b=int(input(" enter b value\t "))
c=int(input("enter c value\t"))
d=int(input("enter d value\t"))

if ( A>b and A>c and A>d ):
    print("A is greatest")
elif (b>A and b>c and b>d):
    print(" b is greatest")
elif(c>A and c>b and c>d):
    print("c is grestest")
else:
    print("d is greatest")


age=int(input("enter your age\t"))
ticket=350
if (age >= 12 and age <=25):
    discount=ticket * 30/100
    total=ticket - discount 
    discount_price_of_ticket=total
    print("discount : ",discount)
    print("this is  your ticket price\t:",discount_price_of_ticket)
else:
    print("350 is your ticket")



#### QUADRANT ####
x=int(input("enter x value"))
y=int(input("enter y value"))
if (x>0 and y>0):
    print("1st quadrant")
elif(x<0 and y<0):
    print("2nd quadrant")
elif(x>0 and y<0):
    print("3rd quadrant")
elif(x<0 and y>0):
    print("4th quadrant")
else:
    print("on the exis")



####  MARKS CALCULATION  ####
math=int(input("enter the marks math marks \t"))
physics=int(input("enter the physics marks\t"))
biology=int(input("enter bio marks \t"))
urdu=int(input("enter urdu marks\t"))
telugu=int(input("enter telugu marks\t")) 
chemistry=int(input("enter chemistry marks\t"))
total=math+physics+biology+urdu+telugu+chemistry/100
percentage=total
if math>35 and physics>35 and biology>35 and urdu>35 and telugu>35 and chemistry >35 :
    print("\t\t{All clear!!}")
    if  percentage>=600:
        print("grade :\t A grade\t","percentage :",percentage,"%")
    elif percentage>=500 and percentage <600 :
        print("grade :\t B grade\t","percentage :",percentage,"%")
    elif percentage>=400 and percentage <500 :
        print("grade :\t C grade\t","percentage :",percentage,"%")
    else:
        print("grade :\t F grade\t","percentage :",percentage,"%")

elif math<35 and physics>35 and biology>35 and urdu>35 and telugu>35 and chemistry >35 :
    print("{maths fail rest of all clear")
elif math>35 and physics<35 and biology>35 and urdu>35 and telugu>35 and chemistry >35 :
    print("physics fail rest of all clear") 
elif math>35 and physics>35 and biology<35 and urdu>35 and telugu>35 and chemistry >35 :
    print("biology fail rest of all clear")
elif math>35 and physics>35 and biology>35 and urdu<35 and telugu>35 and chemistry >35 :
    print("urdu fail rest of all clear")
elif math>35 and physics>35 and biology>35 and urdu>35 and telugu<35 and chemistry >35 :
    print("telugu fail rest of all clear")
elif math>35 and physics>35 and biology>35 and urdu>35 and telugu>35 and chemistry <35 :
    print("chemistry fail rest of all clear")
elif math<35 and physics>35 and biology<35 and urdu>35 and telugu>35 and chemistry >35 :
    print("maths and biology fail rest of all clear")
elif math<35 and physics>35 and biology>35 and urdu<35 and telugu>35 and chemistry >35 :
    print("maths and urdu fail rest of all clear")
elif math<35 and physics>35 and biology>35 and urdu>35 and telugu<35 and chemistry >35 :
    print("maths and telugu fail rest of all clear")
elif math<35 and physics>35 and biology>35 and urdu>35 and telugu>35 and chemistry <35 :
    print("maths and chemistry fail rest of all clear")
elif math>35 and physics<35 and biology<35 and urdu>35 and telugu>35 and chemistry >35 :
    print("physics and biology fail rest of all clear")
elif math>35 and physics<35 and biology>35 and urdu<35 and telugu>35 and chemistry >35 :
    print("physics and urdu fail rest of all clear")
elif math<35 and physics<35 and biology>35 and urdu>35 and telugu<35 and chemistry >35 :
    print("physics and telugu fail rest of all clear")
elif math>35 and physics<35 and biology>35 and urdu>35 and telugu>35 and chemistry <35 :
    print("physics and chemistry fail rest of all clear")
elif math>35 and physics>35 and biology<35 and urdu<35 and telugu>35 and chemistry >35 :
    print("biology and urdu fail rest of all clear")
elif math>35 and physics>35 and biology<35 and urdu>35 and telugu<35 and chemistry >35 :
    print("biology and telugu fail rest of all clear")
elif math>35 and physics>35 and biology<35 and urdu>35 and telugu>35 and chemistry <35 :
    print("biology and chemistry fail rest of all clear")
elif math>35 and physics>35 and biology>35 and urdu<35 and telugu<35 and chemistry >35 :
    print("urdu and telugu  fail rest of all clear")
elif math>35 and physics>35 and biology>35 and urdu<35 and telugu>35 and chemistry <35 :
    print("urdu and chemistry fail rest of all clear")
elif math>35 and physics>35 and biology>35 and urdu<35 and telugu<35 and chemistry <35 :
    print("urdu and chemistry and telugu fail rest of all clear")
elif math>35 and physics>35 and biology>35 and urdu>35 and telugu<35 and chemistry <35 :
    print("telugu and chemistry fail rest of all clear")
elif math<35 and physics<35 and biology>35 and urdu>35 and telugu>35 and chemistry >35 :
    print("maths physics fail rest of clear")
elif math<35 and physics<35 and biology<35 and urdu>35 and telugu>35 and chemistry >35 :
    print("maths physics biology fail rest of all clear ")
elif math<35 and physics<35 and biology<35 and urdu<35 and telugu>35 and chemistry >35 :
    print("maths physics biology urdu fail rest of others clear")
elif math<35 and physics<35 and biology<35 and urdu<35 and telugu<35 and chemistry >35 :
    print("maths physics biology urdu telugu fail chemistry pass ")
elif math>35 and physics>35 and biology<35 and urdu>35 and telugu<35 and chemistry <35 :
        print(" biology telugu chemistry fail rest of all pass ")
else:
    print(" pooro mein fail ")



###### SALARY CALCULATION #####
branch=int(input("please enter your branch\n"))
if(branch==1):
    basic_pay=90000
    print("your basic pay = 90000\n")
    HRA=20/100*basic_pay
    DA=15/100*basic_pay
    TA=12/100*basic_pay
    PA=10/100*basic_pay
    CTA=8/100*basic_pay
elif(branch == 2):
    basic_pay = 80000
    print("your basic pay = 80000\n")
    HRA=25/100*basic_pay
    DA=20/100*basic_pay
    TA=15/100*basic_pay
    PA=8/100*basic_pay
    CTA=3/100*basic_pay
elif(branch == 3 ):
    basic_pay=70000
    print("your basic pay = 70000\n")
    HRA=30/100*basic_pay
    DA=25/100*basic_pay
    TA=20/100*basic_pay
    PA=10/100*basic_pay 
    CTA=5/100*basic_pay
elif(branch == 4):
    basic_pay=60000
    print(" your basic pay = 60000")
    HRA=40/100*basic_pay
    DA=30/100*basic_pay
    TA=25/100*basic_pay
    PA=20/100*basic_pay
    CTA=10/100*basic_pay
else:
    print("invalid branch number")
  
total=basic_pay+HRA+DA+TA+PA+CTA
print("your total salary = ",total,"\n",HRA,"\n",DA,"\n",TA,"\n",PA,"\n",CTA)






###### PTR #####
principle_amount=5000
time=30
rate=10
ptr=principle_amount*time*rate/100
print(ptr)



###### (A+B)**2 #####
a=int(input("enter a value"))
b=int(input("enter b value"))
_1=a**2
_2=b**2
_3=2*a*b
frmla=_1+_2-_3
print(frmla)


#### PALINDROME ####
n=int(input("enter the number"))
rev=0
while n>0:
    rem=n%10
    rev=rev*10+rem
if (rev==n):
    print("palindrome")
else:
    print("not a palindrome")       

####  BANKING APPLICATION ####
print("1. personal loan")
print("2 home loan")
print("3. educational loan")
loan_type=int(input("select your loan type"))
if (loan_type==1):
    principle_amount=200000
    time=2
    intrest=principle_amount*8*time/100
    total=principle_amount+intrest
    print("loan range :\t200000\n","intrest on 2 yr above time :\t8%\n","total give back:\t",total)
elif (loan_type==2):
    principle_amount=500000
    time=6
    intrest=principle_amount*12*time/100
    total=principle_amount+intrest
    print("loan range :\t200000\n","intrest on 6 yr above time :\t8%\n","total give back:\t",total)
elif (loan_type==3):
    principle_amount=300000
    time=7
    intrest=principle_amount*16*time/100
    total=principle_amount+intrest 
    print("loan range :\t200000\n","intrest on 7 yr above time :\t8%\n","total give back:\t",total)
else:
    print("invalid loan type")

 ## amstrong number ###

num=int(input("enter the number"))
no_of_digits=len(str(num))
temp=num
digit_sum=0
while temp>0:
    digit=temp%10
    print("digit:\t\t",digit)
    digit_sum=digit_sum+digit**no_of_digits
    print("digit sum :\t",digit_sum)
    temp=temp//10 
    print("no_of_digits:\t",no_of_digits)     
if digit_sum==num:
    print("amstrong number")
else:
    print("not an amstrong number")


### Number guessing game ###
number = 315 
attempts = 5
while attempts >0:
      guess=int(input("enter your guess"))
      if guess == number :
            print("correct guess !")
            break
      elif guess > number :
            print("guessed too high")
      else:
            print("guessed too low")
            attempts=attempts-1
            if attempts==0 :
              print("GAME OVER !!")

         
# GCD QUESTION
a=625
b=15
n1,n2=a,b
while b!=0:
  rem=a%b
  a=b
  b=rem
  break
print(a) 



# SUM OF DIGITS 
n=int(input("enter your number "))
sum=0
while n>0:
      digit=n%10
      sum=sum+digit
      n=n//10
print("sum of digits :",sum)

## PRIME NUMBER ##
num=int(input("enter the number "))
is_prime= True 

if num<=1:
      is_prime= False
else:
       i=2
       while i*i <=num:
             if num % i==0:
                 is_prime=False 
                 break
             i= i+1
if is_prime:
      print("prime number")
else:
      print("non prime number") 


##DECIMAL TO BINARY##
n=int(input("enter the number "))
binary=""
while n>0:
      rem=n%2
      binary= str(rem) + binary
      n=n//2
      print(binary)

##*******LCM*********##
a=int(input("enter the number"))
b=int(input("enter the number"))
if a>b:
      lcm=a
else:
      lcm=b
while True:
      if lcm%a==0 and lcm%b==0:
            print(f"the number of {a} and {b} is {lcm}.")
            break 
            lcm +=1  


#### PALINDROME ####

n=int(input("enter your number "))
x=n
rev=0
while n > 0:
  rem = n % 10
  rev = rev * 10 + rem
  n=n//10
if rev==x:
      print("palindrome") 
else:
      print("not a palindrome")

























