import random

#getting user input to define variables
name = input("What is your name? ")
print("Hello " + name + "!")
question = input("What would you like to ask the Magic 8 Ball?! ")
answer = ""
random_number = random.randint(1,9)


#if else statements, could use a switch
if random_number == 1:
  answer = "Yes - definitely"
elif random_number == 2:
  answer = "It is decidedly so"
elif random_number == 3:
  answer = "Without a doubt"
elif random_number == 4:
  answer = "Reply hazy, try again"
elif random_number == 5:
  answer = "Ask again later"
elif random_number == 6:
  answer = "Better not tell you now"
elif random_number == 7:
  answer = "My sources say no"
elif random_number == 8:
  answer = "Outlook not so good"
elif random_number == 9:
  answer = "Very doubtful"
else:
  answer = "Error"

#ensures the user has answered the questions and prints the answer!
if name == "":
  print("Question: " + question)
  print("Magic 8 ball says: " + answer)
elif question == "":
  print("Magic 8 ball cannot provide a fortune without a question!")
else:
  print(name + " asks: " + question)
  print("Magic 8 ball says: " + answer)
