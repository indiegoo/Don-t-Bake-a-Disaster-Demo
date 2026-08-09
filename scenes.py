from colors import RED, RESET, BOLD, BRIGHT_RED, ITALIC, MAGENTA, BLUE
import time


def text_pacing(text, delay = 0.001 ):
    for char in text:
      print(char, end='', flush= True)
      time.sleep(delay)
    print("")
         
       
def intro_scene(name):
    player_name = name
    text_pacing(f"Welcome to another day at the Mysterio Bakery. It has been a very busy one too !\n")
    text_pacing(f"Closing your eyes to take a deep breath. You begin to levitate and think about"
          f" the increase in demand of orders lately\n")
    text_pacing(f"{player_name}: I'm happy about the traffic of business "
          f"but its become more challenging as the days pass to keep up.\n")

    text_pacing(f"{player_name}: Lucky for me, I can finally can relax after wrapping up that last order!")
    print(f"\n\t\t\t{BLUE}{BOLD}Unknown{RESET}: SQUAWK! ANOTHER INCOMING ORDER! SQUAWK!\n")
    text_pacing( "...\n ", delay = 0.5)
    text_pacing(f"{player_name}: Oh well. There goes the rest of my evening.\n")
    text_pacing("Sound of wings flapping through the halls interrupts the peacefully silence.")
    text_pacing("Perched on a nearby table surrounded by offerings and artifacts, a black haired raven holds a letter inside his claw.")


    text_pacing(f"{BLUE}{BOLD}Unknown{RESET}: D-Did you hear me, {player_name}?")

    text_pacing(f"{player_name}: Mortimer, I heard you well.")
    text_pacing(f"{player_name}: Thank you for bring this to me.")
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: I know you just finished for the day, but a man suddenly came in looking for the owner!")
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: I tried to tell him we were closed for the day, but he just wouldn't take no for an answer!")
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: He insisted on me giving this letter to you. Whatever he wanted seems really important "
        "so I thought you should take a look at this.")
    text_pacing("Holds out hand.")
    text_pacing(f"{player_name}: Let me read it, please.")

    print(f"""
    \tDear {player_name},
    \n
    I hope this letter finds you in good health and standing, because unfortunately I am not.
    I am in urgent need of your help. I work as a traveling monster hunter. As you could imagine, it goes without 
    saying that my line of work would cause a certain group of individuals to hold disdain towards me.
    One month ago, I was treking through the forest my way back from a job, when I was attack by a feral werewolf?!
    I'm lucky I even made it out alive!
    But I was bitten and of course it was a on full moon... 
    
    And if I don't want to turn into one on the next full moon, I need an antidote!!!
    I have been traveling from town to town looking for someone skilled enough to help me when I heard a young couple
    speak of your magicial bakery, "Mysterio". 
    
    Please help me, 
    
    M. Hunter. 
    """)

    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: I'm sorry {player_name} maybe I should have given it to you later.")
    text_pacing(f"{player_name}: Don't be Mortimer. You were right to bring this letter to me!")
    text_pacing("You feel your feet ground you to the floor.")

    text_pacing(f"{player_name}: I need to get started on this order right away.")
    text_pacing(f"{player_name}: Lucky for Mr. Hunter I know exactly what to do.")

def library_scene(name):
    player_name = name
    text_pacing(f"{player_name}: Now that I have my book, I'm sure I can find a spell to fix his curse.")
    text_pacing(f"{player_name}: It should be under Cures for Unfortunate Transformations.")
    text_pacing(f"{player_name}: Turned into a frog? No that's not the one...")
    text_pacing(f"{player_name}: Want to be turned into a real boy....Yikes") 
    text_pacing(f"{player_name}: OH! Here it is, the cure for werewolf bites.") 
    text_pacing(f"{player_name}: In order to stop the transformation I need to bake a Moonlight Blessed Cake.")
    text_pacing(f"{player_name}: It will require six ingredients and I know exactly where to find them.") 
    text_pacing(f"{player_name}: Cake Mix from the Kitchen, Health Potion from the Potion Lab, Wolfsbane from the Garden, Crystal from the Cavern, and Moss from the Forest.")

def kitchen_scene():
    text_pacing("You place the Cake Mix, Health Potion, Wolfsbane, Crystal, and  Moss onto the table.")
    text_pacing("")

def climax_scene():
        pass


