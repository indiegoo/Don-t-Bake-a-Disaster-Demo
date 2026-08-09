# INDIA FRANKLIN
# AUGUST 6TH, 2026
#IT - 140 MODULE 6: PROJECT TWO
from scenes import intro_scene, library_scene, climax_scene
from colors import GREEN, RESET, MAGENTA, BRIGHT_RED, CYAN, YELLOW, BRIGHT_BLUE, BRIGHT_WHITE, RED


print("DON'T BAKE A DISASTER: Magical Baking Adventure! <3\n")

# SECRET CODES


# List of move commands
directions = ["north", "south", "east", "west"]
inventory = []
cake_baked = False
have_grimoire = False

rooms = {"Shrine" :
             {"description": "A sacred stone shrine glimmers from the candlelight and incenses.",
                     "east" : "Garden"},
         "Garden" :
             {"description": "A lush garden filled with beautiful flowers and exotic herbs. You hear the music of the pond.",
                     "north" : "Forest", "east" : "Cavern", "west" : "Shrine", "south" : "Kitchen", "item" : "Wolfsbane", "item_message" : f"Can't have a werewolf anotidote without our {BRIGHT_BLUE}special ingredient{RESET}, or at least thats what the recipe says. \nEnter \"{BRIGHT_BLUE}Wolfsbane{RESET}\" to pick {BRIGHT_BLUE}Wolfsbane{RESET}"},
         "Kitchen" :
             {"description": "A warm kitchen with the smell of a freshly baked loaf of bread",
                      "north" : "Garden", "west" : "Library", "east" : "Potion Lab", "south" : "Cellar", "item" : "Cake Mix", "item_message": f"Enter \"{BRIGHT_WHITE}Cake Mix{RESET}\" to grab the {BRIGHT_WHITE}Cake Mix{RESET}"},
         "Library" :
             {"description": "Rows of mystical and otherworldy books line the shelves. The scent of parchment and ink fill the air.",
                 "east" : "Kitchen", "item": "Grimoire", "item_message" : f"Searching the shelves, you spot in the row of {YELLOW}magical books{RESET} next to your desk. Enter \"{YELLOW}Grimoire{RESET}\" to grab the {YELLOW}Grimoire{RESET}"},
         "Forest" :
             {"description": "There is magic in the air, the trees whisper songs of those who've come before you.",
                 "south" : "Garden", "item": "Moss", "item_message": f"There's some glistening {GREEN}moss{RESET} on the trees. Enter \"{GREEN}Moss{RESET}\" to gather {GREEN}Moss{RESET}"},
         "Potion Lab" :
             {"description": "Potions, elixirs and magical ingredients are sorted neatly in cabinets. Empty bottles are scatterd along the table. ",
                     "west" : "Kitchen", "item" : "Health Potion", "item_message" : f"A {BRIGHT_RED}liquid bubbles{RESET} in the cauldron. Kinda smells like candyapples and cinnamon? Enter \"{BRIGHT_RED}Health Potion{RESET}\" to bottle {BRIGHT_RED}Health Potion{RESET}"},
         "Cavern" :
             {"description": "Glittering gems glows from the walls of the cavern. It's beautiful here, especially at night.",
                      "west" : "Garden", "item" : "Crystal", "item_message" : f"You see a pulsing {MAGENTA}glow{RESET} coming from the wall. Enter \"{MAGENTA}Crystal{RESET}\" to mine {MAGENTA}Crystal{RESET}"},
         "Cellar" :
             {"description": "A cold, dimmly lit room illuminated by a lanturn. Barrels of wine are stacked against the wall. As you pass by you smell something sweet...",
                     "north" : "Kitchen", "item": "Evil Cake", "item_message" : f"Menacing {RED}Evil Cake{RESET} lurches from behind the barrel!"}
         }

current_room = "Shrine"

# START OF GAME

player_name = input("What is my name?: ")
print(f"That's right! My name is {player_name}!")

intro_scene(player_name)
while True:
    if not cake_baked and len(inventory) == 6:
        if current_room == "Kitchen":
            print("Time to bake the cake!")
            cake_baked = True
            inventory = ["Grimoire"]
            print("Heard a noise coming from downstairs. Go to the Cellar.")
        else:
            print("I have all of the ingredients needed. I should head to the Kitchen.")

    # Info about current room
    if rooms.get(current_room).get("description") != None:
        print("✧⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧˙⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧")
        print(rooms.get(current_room).get("description"))
    print(f"You are at the {current_room} ")
    print(f"\nInventory: {inventory}")

    
    # Handles user input
    print("\nCommands:")
    for direction in ['North', 'South', 'East', 'West']:
        if(rooms.get(current_room).get(direction.lower()) != None):
            print(f"{direction} - {rooms.get(current_room).get(direction.lower())}")
    if rooms.get(current_room).get("item") != None: # If current room has an item
        if have_grimoire:
            print(f"{rooms.get(current_room).get("item_message")}")
        else: # No Grimoire in inventory
            if current_room == "Library":
                print(rooms.get(current_room).get("item_message"))
            else:
                print("I need to head to the Library first.")
                print("")
    user_input = input("What should I do?: ").strip().lower()


    
    if user_input in directions:
        if rooms.get(current_room).get(user_input) == None:
            print("Can't go that way.")
        # Trying to enter the cellar without 
        elif not cake_baked and current_room == "Kitchen" and user_input == "south":
            print("I don't need to go in there right now.")
        else:
            current_room = rooms.get(current_room).get(user_input)
            if current_room == "Cellar":
                climax_scene()
            
        # Item collection logic
    elif rooms.get(current_room).get("item") != None and user_input == rooms.get(current_room).get("item").lower():
            item_name = rooms.get(current_room).get("item")
            if item_name == "Grimoire":
                have_grimoire = True
                library_scene(player_name)
                inventory.append(item_name)
                rooms.get(current_room).pop("item")
            elif have_grimoire == False:
                print("I don't need that yet.")
            else:
                inventory.append(item_name)
                rooms.get(current_room).pop("item")

            print(f"\nItem collected: {item_name}")

    else:
        print("I'm not sure where that is... Let's try that again.\n")
    print("==============================================================")

    
    