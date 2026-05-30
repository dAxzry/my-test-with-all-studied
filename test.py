import time

name = input("Enter your name: ")
age = int(input("Enter your age: "))
fav_game = input("Enter your favourite game: ")

def info(names, ages, fav_games):
    print(f"Your name is {names}")
    time.sleep(1)
    print(f"You are {ages} ")
    time.sleep(0.5)
    print(f"Your favourite game is {fav_games}")

info(name, age, fav_game)
time.sleep(2)

if age <18: 
    print("You are a minor")
else:
    print("You are an adult")

game_list = ["Minecraft", "Roblox", "HOI4"]

time.sleep(2)

for game in game_list:
    print(game)
    time.sleep(2)