# INDIA FRANKLIN
# AUGUST 6TH, 2026
#IT - 140 MODULE 6: PROJECT TWO



from scenes import intro_scene, library_scene, climax_scene,kitchen_scene,pause, bad_end,good_route,ritual_scene
from colors import GREEN, RESET, MAGENTA, BRIGHT_RED, CYAN, YELLOW, BRIGHT_BLUE, BRIGHT_WHITE, RED,ITALIC, BOLD


print("DON'T BAKE A DISASTER: Magical Baking Adventure! <3\n")

# SECRET CODES


# List of move commands
directions = ["north", "south", "east", "west"]
inventory = []
cake_baked = False
have_grimoire = False
cellar_triggered = False

rooms = {"Shrine" :
             {"description": "A sacred stone shrine glimmers from the candlelight and incenses.",
                     "east" : "Garden"},
         "Garden" :
             {"description": "A lush garden filled with beautiful flowers and exotic herbs. You hear the music of the pond.",
                     "north" : "Forest", "east" : "Cavern", "west" : "Shrine", "south" : "Kitchen", "item" : "Wolfsbane", "item_message" : f"Can't have a werewolf anotidote without our {BRIGHT_BLUE}special ingredient{RESET}, or at least that\'s what the recipe says. \nEnter \"{BRIGHT_BLUE}Wolfsbane{RESET}\" to pick {BRIGHT_BLUE}Wolfsbane{RESET}"},
         "Kitchen" :
             {"description": "A warm kitchen with the smell of a freshly baked bread", "corrupted_description" : "A destroyed room filled with wreckage",
                      "north" : "Garden", "west" : "Library", "east" : "Potion Lab", "south" : "Cellar", "item" : "Cake Mix", "item_message": f"Searching the pantry you think \"The antidote definitely would taste delicious as a {BRIGHT_WHITE}fluffy vanilla cake!{RESET} "
                                                                                                                                              f"Enter \"{BRIGHT_WHITE}Cake Mix{RESET}\" to grab the {BRIGHT_WHITE}Cake Mix{RESET}"},
         "Library" :
             {"description": "Rows of mystical and otherworldy books line the shelves. The scent of parchment and ink fill the air.",
                 "east" : "Kitchen", "item": "Grimoire", "item_message" : f"Searching the shelves, you spot something glittering in the row of {YELLOW}magical books{RESET} next to your desk. Enter \"{YELLOW}Grimoire{RESET}\" to grab the {YELLOW}Grimoire{RESET}"},
         "Forest" :
             {"description": "There is magic in the air, the trees whisper songs of those who've come before you.",
                 "south" : "Garden", "item": "Moss", "item_message": f"There's some glistening {GREEN}moss{RESET} on the trees. Enter \"{GREEN}Moss{RESET}\" to gather {GREEN}Moss{RESET}"},
         "Potion Lab" :
             {"description": "Potions, elemental and magical ingredients are sorted neatly in cabinets. Empty bottles are scatterd along the table. ",
                     "west" : "Kitchen", "item" : "Health Potion", "item_message" : f"A {BRIGHT_RED}liquid bubbles{RESET} in the cauldron. Kinda smells like candy apples and cinnamon? Enter \"{BRIGHT_RED}Health Potion{RESET}\" to bottle {BRIGHT_RED}Health Potion{RESET}"},
         "Cavern" :
             {"description": "Glittering gems glows from the walls of the cavern. It's beautiful here, especially at night.",
                      "west" : "Garden", "item" : "Crystal", "item_message" : f"You see a pulsing {MAGENTA}glow{RESET} coming from the wall. Enter \"{MAGENTA}Crystal{RESET}\" to mine {MAGENTA}Crystal{RESET}"},
         "Cellar" :
             {"description": f"{RED}Malicious Energy fills the air!{RESET} A RAVENOUS CREATURE IS GAINING ON YOU!",
                     "north" : "Kitchen", "item": "Evil Cake", "item_message" : f"{CYAN}{ITALIC}I NEED TO GET OUT OF HERE!!!{RESET} "}
         }

current_room = "Shrine"

# START OF GAME

player_name = input("What is my name?: ")
print(f"{CYAN}{ITALIC}\"That's right! My name is {player_name}!\"{RESET}\n")
print("✧⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧˙⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧")

intro_scene(player_name)
while True:
    if not cake_baked and len(inventory) == 6:
        if current_room == "Kitchen":
            pause(0.1)
            kitchen_scene(player_name)
            cake_baked = True
            villain = True
            inventory = ["Grimoire"]
            print(f"{RED}{ITALIC}{BOLD}Go to the Cellar.{RESET}")
            print("==============================================================")
        else:
            pass
    elif not cake_baked and len(inventory) != 6 and have_grimoire is True:
        if current_room == "Shrine":
          print(f"{CYAN}{ITALIC}\"There's nothing here.\"{RESET}")
          print("==============================================================")
    elif cake_baked is True and have_grimoire is True:
        pass


    # Info about current room
    if rooms.get(current_room).get("corrupted_description") is not None and cake_baked is True:
        print("✧⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧˙⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧")
        print(rooms.get(current_room).get("corrupted_description"))

    elif rooms.get(current_room).get("description") is not None:
        print("✧⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧˙⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧")
        print(rooms.get(current_room).get("description"))
    print(f"You are at the {current_room} ")
    print(f"\nInventory: {inventory}")


    
    # Handles user input
    print("\nCommands:")
    for direction in ['North', 'South', 'East', 'West']:
        if rooms.get(current_room).get(direction.lower()) is not None:
            print(f"{direction} - {rooms.get(current_room).get(direction.lower())}")
    if rooms.get(current_room).get("item") is not None: # If current room has an item
        if have_grimoire:
            print(f"{rooms.get(current_room).get("item_message")}")
        else: # No Grimoire in inventory
            if current_room == "Library":
                print(rooms.get(current_room).get("item_message"))
            else:
                print(f"{CYAN}{ITALIC}\"I need to head to the Library first.\"{RESET}")
                print("")
    if rooms.get(current_room).get("item") is None and not cake_baked and len(inventory) == 6 and have_grimoire is True: #If current room has no item
        print(f"{CYAN}{ITALIC}\"I have all of the ingredients needed. I should head to the Kitchen.\"{RESET}")


    user_input = input("What should I do?: ").strip().lower()

        # Keeps tract if cellar scene has run
    if cellar_triggered:
           # Game over
        if current_room == "Kitchen" and user_input == "south":
            print(f"{CYAN}{ITALIC}I can't run away. I must protect my home!{RESET}")
            print("You enter the cellar again.")
            print(f"CrAcK! {player_name} was snapped in half and gobbled up.")
            pause(delay=0.1)
            print("Game Over.")
            break
            # Good End
        elif  current_room == "Garden" and user_input == "west":
            ritual_scene(player_name)  # shrine ritual
            pause(delay=0.1)
            print("Congratulation ✧⁺⸜(･ ᗜ ･ )⸝⁺✧ ")
            print("YOU BEAT THE GAME!")
            print("Thanks for playing! ")
            break

        elif cellar_triggered and current_room != "Shrine":

              print("\n==============================================================")
              print(f"{CYAN}{ITALIC}\"I NEED TO GET TO THE SHRINE!\"{RESET}")

    
    if user_input in directions:
        if rooms.get(current_room).get(user_input) is None:
            print("Can't go that way.")
        # Trying to enter the cellar without
        elif not cake_baked and current_room == "Kitchen" and user_input == "south":
            print("\n==============================================================")
            print(f"{CYAN}{ITALIC}\"I don't need to go in there right now.\"{RESET}")


        else:
            current_room = rooms.get(current_room).get(user_input)
               # Entering Cellar
            if current_room == "Cellar" and cellar_triggered is False:
                cellar_triggered = True
                pause(delay=0.1)
                climax_scene()
                print("==============================================================")
                print("✧⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧˙⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧")
                print("Make your choice: \"Yes\" or \"No\"\n")

                user_selection = input("Enter: ").lower()
                print("==============================================================\n")
                if user_selection == "yes":
                    bad_end(player_name)
                    print("Try Again.\n")
                    current_room = "Kitchen"
                    cellar_triggered = False

                elif user_selection == "no":
                    good_route(player_name)
            elif cellar_triggered and current_room == "Kitchen" and user_input == "north":
                print(
                    f"{CYAN}{BOLD}{player_name}{RESET} places a holding spell and levitates the destructive remains in front of the door.\n ")
                pause(delay=0.1)
                print(f"{CYAN}{BOLD}{player_name}{RESET}: That should hold it...but not for long!")





        # Item collection logic
    elif rooms.get(current_room).get("item") is not None and user_input == rooms.get(current_room).get("item").lower():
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
            print("==============================================================")
            print(f"\nItem collected: {item_name}⋆⭒˚.⋆")

        # Invalid input logic
    else:
        print("\n==============================================================")
        print(f"{CYAN}{ITALIC}I'm not sure where that is... Let's try that again.{RESET}")
    print("==============================================================")
    pause(delay=0.1)

