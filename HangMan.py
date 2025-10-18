import random
# list_of_words = [
#     [
#     "cat", "dog", "sun", "moon", "tree", "book", "fish", "bird", "box", "hat", 
#     "star", "frog", "lamp", "duck", "ball", "run", "jump", "play", "kite", "door"
#     ],
#     [
#     "apple", "banana", "orange", "purple", "yellow", "green", "flower", "guitar",
#     "jungle", "planet", "school", "pencil", "jigsaw", "spoon", "kitchen", "holiday",
#     "picture", "monkey", "elephant", "building", "window", "cookie", "jacket", 
#     "rocket", "computer", "bottle", "library", "giraffe"
#     ],
#     [
#     "television", "refrigerator", "antidisestablishmentarianism", "rhythm",
#     "psychology", "aquarium", "encyclopedia", "unbelievable", "exaggerate", 
#     "consequence", "extravagant", "unfortunately", "phenomenon", "disadvantage",
#     "mischievous", "xylophone", "juxtapose", "awkward", "pneumonia", "colonel"
#     ],
#     [
#     "lion", "tiger", "zebra", "giraffe", "kangaroo", "dolphin", "whale", 
#     "penguin", "snake", "squirrel", "chimpanzee", "hippopotamus", "rhinoceros", "alligator", "ostrich"
#     ],
#     [
#     "india", "usa", "china", "japan", "brazil", "egypt", "canada", "mexico",
#     "germany", "france", "australia", "italy", "spain", "argentina", "nigeria", "korea"
#     ]
# ]

# random_sublist = random.choice(list_of_words)
# choosen_word = random.choice(random_sublist)

hangman_logo = """ 
     _   _    _    _   _   ____  __  __    _    _   _ 
    | | | |  / \  | \ | | / ___||  \/  |  / \  | \ | |
    | |_| | / _ \ |  \| | \___ \| |\/| | / _ \ |  \| |
    |  _  |/ ___ \| |\  |  ___) | |  | |/ ___ \| |\  |
    |_| |_/_/   \_\_| \_| |____/|_|  |_/_/   \_\_| \_|

        ╔═══╗
        ║   ║
        ║   O
        ║  /|\  
        ║  / \ 
        ║
    ════╩═════════
    H A N G M A N

 """

list_temp =  [
    "cat", "dog", "sun", "moon", "tree", "book", "fish", "bird", "box", "hat", 
    "star", "frog", "lamp", "duck", "ball", "run", "jump", "play", "kite", "door"
    ]

hangman_stages = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
"""
]

print(hangman_logo)

choosen_word = random.choice(list_temp)
# print(choosen_word)

lenght_of_choosen_word = len(choosen_word)
print(lenght_of_choosen_word*("_"))

game_over = False
correct_words= []

lives = 6

while not game_over:
    display =""
    guess = input(f"Guess the letters of the word \n The word consists of {lenght_of_choosen_word} letters :").lower()
    if guess in correct_words:
        print(f"The word {guess} is already , try another word...!")

    for letter in choosen_word:
        if letter == guess:
            display += guess
            correct_words.append(guess)
        elif letter in correct_words:
            display += letter
        else:
            display += "_"

            
    print(display)
    
    if "_" not in display:
        game_over = True
        print("\n \t \t ""|-|-|-||____You Won____||-|-|-| \n")
    else:
        if guess not in choosen_word:
            print(hangman_stages[6 - lives])
            lives -= 1
            print(f"lives left: {lives}")
            if lives < 0:
                game_over = True
                print(f"\n \t \t You Lost. The word was:\'{choosen_word}\'")

