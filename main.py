import random
game_option=["rock","paper","scissors"]
Player_score=0
computer_score=0
round=int(input("Enter the Round you want to play:"))
for i in range(round):

  print("=================================")

  print(f"you want to play {round} Round ")
  round -=1
  print(f" Remeaning round :",round )

  print("=================================")

  player_choice=input("Enter the your choice:")


  computer_choice=random.choice(game_option)


  if player_choice==computer_choice:
    print("====================================")
    print("player_choice   :   ",player_choice)
    print("computer_choice : ",computer_choice)
    print("====================================")

    print("====================================")
    print("Match Draw")
    print("====================================")
  elif player_choice=="rock" and computer_choice=="scissors":
    print("====================================")
    print("player_choice   :   ",player_choice)
    print("computer_choice : ",computer_choice)
    print("====================================")

    Player_score +=1

    print("====================================")
    print("Rock beats Scissors,so Player Win")
    print("====================================")

  elif player_choice=="paper" and computer_choice=="rock":

    print("====================================")
    print("player_choice   :   ",player_choice)
    print("computer_choice : ",computer_choice)
    print("===================================")

    Player_score +=1
    print("====================================")
    print("Paper beats Rock,so Player Win")
    print("====================================")

  elif player_choice=="scissors" and computer_choice=="paper":
    print("====================================")
    print("player_choice   :   ",player_choice)
    print("computer_choice : ",computer_choice)
    print("====================================")

    Player_score +=1

    print("====================================")
    print("Scissors beats Paper,so Player Win")
    print

  elif player_choice=="rock" and computer_choice=="paper":
    print("====================================")
    print("player_choice   :   ",player_choice)
    print("computer_choice : ",computer_choice)
    print("====================================")

    computer_score +=1
    print("====================================")
    print("Paper beats Rock,so Computer Win")
    print("====================================")

  elif player_choice=="paper" and computer_choice=="scissors":

    print("====================================")
    print("player_choice   :   ",player_choice)
    print("computer_choice : ",computer_choice)
    print("====================================")

    computer_score +=1

    print("====================================")
    print("Scissors beats Paper,so Computer Win")
    print("====================================")

  elif player_choice=="scissors" and computer_choice=="rock":
    print("====================================")
    print("player_choice   :   ",player_choice)
    print("computer_choice : ",computer_choice)
    print("====================================")

    computer_score +=1
    print("====================================")
    print("Rock beats Scissors,so Computer Win")
    print("====================================")

  else:
    print("your choice is wronge:")

print("============================================")
print(f"The Final Result of player  is    :{Player_score}")
print(f"The Final Result of computer  is  :{computer_score}")
print("============================================")

if Player_score>computer_score:
  print("=====================")
  print("=====================")
  print("Player Win")
  print("=====================")
  print("=====================")
elif Player_score<computer_score:
  print("=====================")
  print("=====================")
  print("   Computer Win   ")
  print("=====================")
  print("=====================")
else:

  print("=====================")
  print("     Match Draw   ")
  print("=====================")
