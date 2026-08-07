# INDIA FRANKLIN
# AUGUST 6TH, 2026
#IT - 140 MODULE 6: PROJECT TWO


# START

print("DON'T BAKE A DISASTER: Magical Baking Adventure! <3")

directions = ["north", "south", "east", "west"]
inventory = []

rooms = {"Shrine" :
             {"description": "A sacred stone shrine glimmers from the candlelight and incenses.",
               "east" : "Garden"},
         "Garden" :
             {"description": "A lush garden filled with beautiful flowers and exotic herbs. You hear the music of the pond.",
                     "north" : "Forest","east" : "Cavern", "west" : "Shrine", "south" : "Kitchen", "item" : "Wolfsbane",},
         "Kitchen" :
             {"description": "A warm kitchen with the smell of a freshly baked loaf of bread",
                      "north" : "Garden", "east" : "Library", "west" : "Potion Lab", "item" : "Cake Mix"},
         "Library" :
             {"description": "Rows of mystical and otherworldy books line the shelves. The scent of parchment and ink fill the air.",
                      "west" : "Kitchen", "item": "Grimoire"}

         }

current_room = "Shrine"



while True:
    # Info about current room
    print(rooms.get(current_room).get("description"))
    print(f"You are at the {current_room} ")
    print(f"Inventory: {inventory}")
    if rooms.get(current_room).get("item") != None:
        print(f"{rooms.get(current_room).get("item")}")


    # Handles user input
    user_input = input("Where should I go? (North, South, East, West): ").strip().lower()
    if user_input in directions:
        if rooms.get(current_room).get(user_input) == None:
            print("Can't go that way.")
        else:
            current_room = rooms.get(current_room).get(user_input)


    elif rooms.get(current_room).get("item") != None and user_input == rooms.get(current_room).get("item").lower():
            inventory.append(rooms.get(current_room).get("item"))
            item_name = rooms.get(current_room).get("item")
            rooms.get(current_room).pop("item")
            print(f"Item collected. You gathered {item_name}")

    else:
        print("I'm not sure where that is... Let's try that again.")
    print("==============================================================")