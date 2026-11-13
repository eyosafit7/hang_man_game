import random 

print(" ")
print("---------- HANG_MAN_GAME -----------")
print(" ")


def draw_img(life):
    print("       ----    ")
    print("       |   |   ")

    if life < 6:
        print("       0   |   ")
    else:
        print("           |   ")

    if life < 3:
        print("      /|\\  |   ")
    elif life < 4:
        print("      /|   |   ")
    elif life < 5:
        print("       |   |   ")
    else:
        print("           |   ")

    if life < 1:
        print("      / \\  |   ")
    elif life < 2:
        print("      /    |   ")
    else:
        print("           |   ")

    print("           |   ")

def search(word,letter):
    count = 0
    for i in range(len(word)):
        if word[i] == letter:
            char_gotten[i] = word[i]
            count += 1
    return count

word_package = {
    "animals" : ["tiger","lion","fish","cat","dog","rat","elephant","zebra","donkey","horse","puppy","capbra"],
    "technology" : ["television","program","code","graph","python","phone","game","course","animation","java"],
    "country" : ["ethiopia","japan","kenya","america","italy","spain","argentina","portugal","brazil","india"],
    "plants" : ["banana","mango","papaya","watermelon","lemon","tree","fruit","leaf","root","strawberry",'cherry']
}
hint = random.choice(['animals','technology','country','plants'])
guess_words = random.choice(word_package[hint])
left_life = 6
char_gotten = ["_"] * len(guess_words)
gotten = []
missed = []
draw_img(left_life)

while left_life > 0 and "_" in char_gotten:
    print(f"guess the word: {" ".join(char_gotten)}")
    user_data = input("guess a character: ").lower()

    if user_data == "quit":
        break

    elif user_data == "help":
        print("Quit : to exit from the game")
        print("Hint : to get the hint in exchange of '3' life")

    elif user_data == "hint":
        if left_life <= 3:
            print("you need atleast '3' life to get hint")
            continue
        left_life -= 3
        print(f"you exchanged '3' life with hint")
        print(f"Hint : the catagory of '{hint}'")

    elif len(user_data) == 1 and user_data.isalpha():
        count = search(guess_words,user_data)

        if count > 0:
            if user_data in gotten:
                print(f"do not repeat {user_data} you already got it!")
            else:
                print(f"you got {count}({user_data})!")
                gotten.append(user_data)
        else:
            if user_data not in missed:
                left_life -= 1
                print(f"you missed, {left_life} life left!")
                missed.append(user_data)
            else:
                print(f"you already typed {user_data} and failed")
        print(" ")
    else:
        print(f"{user_data} is not valid, type one letter only")
    draw_img(left_life)
    print("---------------    ---------------")

if "_" not in char_gotten:
    print("you won!")
else:
    print(f"you lost!")
    
print(f"the word was {guess_words}")
print(" ")



