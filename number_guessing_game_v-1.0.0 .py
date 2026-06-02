#Number guessing game 
import random as r         #importing random module

def diff_esy():           #function for easy level
    ai_choice=r.randrange(1,10)
    i=1
    score=0
    while i<=5:
        i+=1
        pl_choice=int(input('Enter your number(from 1 to 10)'))
        print('chances remaing',(5-i+1))
        if ai_choice==pl_choice:
            score+=10
            print('Guessed correctly')
            ai_choice=r.randrange(1,10)
        elif ai_choice<pl_choice:
            print('Guessed high')
        else :
            print('Guessed low')
    print('Your score :',score)

def diff_med():         #function for medium level
    ai_choice=r.randrange(1,50)
    i=1
    score=0
    while i<=5:
        i+=1
        pl_choice=int(input('Enter your number(from 1 to 50)'))
        print('chances remaing',(5-i+1))
        if ai_choice==pl_choice:
            score+=50
            print('Guessed correctly')
            ai_choice=r.randrange(1,50)
        elif ai_choice<pl_choice:
            print('Guessed high')
        else :
            print('Guessed low')
    print('Your score :',score)

def diff_hrd():             #function for hard level
    ai_choice=r.randrange(1,100)
    i=1
    score=0
    while i<=5:
        i+=1
        pl_choice=int(input('Enter your number(from 1 to 100)'))
        print('chances remaing',(5-i+1))
        if ai_choice==pl_choice:
            score+=10
            print('Guessed correctly')
            ai_choice=r.randrange(1,100)
        elif ai_choice<pl_choice:
            print('Guessed high')
        else :
            print('Guessed low')
    print('Your score :',score)

def diff_extre():       #function for extreme level
    ai_choice=r.randrange(1,500)
    i=1
    score=0
    while i<=5:
        i+=1
        pl_choice=int(input('Enter your number(from 1 to 500)'))
        print('chances remaing',(5-i+1))
        if ai_choice==pl_choice:
            score+=50
            print('Guessed correctly')
            ai_choice=r.randrange(1,500)
        elif ai_choice<pl_choice:
            print('Guessed high')
        else :
            print('Guessed low')
    print('Your score :',score)

#Instruction's'
print('Welcome to NUMBER GUESSING GAME')
print('You have 5 chances')
print('MENU')
print('1. Easy')
print('2. Medium')
print('3. Hard')
print('4. Extreme')
print('Enjoy')

#Asking user choice for levels type
diff_choice=int(input('Enter your choice(from serial number:)'))

if diff_choice ==1:
    diff_esy()
elif diff_choice ==2:
    diff_med()
elif diff_choice ==3:
    diff_hrd()
elif diff_choice ==4:
    diff_extre()

print('Thanks for playing visit again')