import random
print("rock paper scissor")
options=["rock","paper","scissor"]
user=input("enter your choice:")
computer=random.choice(options)
print("computer:",computer)
#tie case
if user==computer:
    print("it is a tie")
#user win cases
elif user=="rock"and computer=="scissors":
    print("you win")
elif user=="scissors"and computer=="papers":
    print("you win")
elif user=="paper"and computer=="rock":
    print("you win")
#computer win cases
elif computer=="rock"and user=="scissors":
    print("you win")
elif computer=="scissors"and user=="papers":
    print("you win")
elif computer=="paper"and user=="rock":
    print("you win")
#invalid case
else:
    print("invalid input")
