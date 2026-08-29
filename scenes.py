from colors import CYAN, RESET, BOLD,  MAGENTA, BLUE,BRIGHT_RED, BRIGHT_WHITE,GREEN,BRIGHT_BLUE,ITALIC,RED
import time
DEBUG_MODE = False

def pause(delay = 0.4):

    if not DEBUG_MODE: time.sleep(delay)

def text_pacing(text, delay = 0.03):
    for char in text:
      print(char, end='', flush= True)
      if not DEBUG_MODE:
          time.sleep(delay)
    pause()
    print("")

       
def intro_scene(name):
    player_name = name
    text_pacing(f"Welcome to another day at the Mysterio Bakery.")

    text_pacing(f"Closing your eyes to take a deep breath, you begin to levitate off the ground. Lately, you think about"
          f" the rise in demands in orders.\n")

    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: I'm happy about the increase of business we are getting "
          f"but its becoming far more challenging to keep up these days.\n")

    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Lucky for me, I can finally can relax after wrapping up that last order!")
    pause(0.1)
    text_pacing(f"\n\t\t\t{BLUE}{BOLD}Unknown{RESET}: SQUAWK! ANOTHER INCOMING ORDER! SQUAWK!\n", delay= 0.01)
    text_pacing( "...\n ", delay = 0.5)

    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Oh well. There goes the rest of my evening.\n")

    text_pacing("Sound of wings flapping through the halls interrupts the peacefully silence.")

    text_pacing("Perched on a nearby table surrounded by offerings and artifacts, a black haired raven holds a letter inside his claw.\n")



    text_pacing(f"{BLUE}{BOLD}Unknown{RESET}: D-Did you hear me, {player_name}?\n")

    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Mortimer, I heard you very well actually.\n")


    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: I know you just finished for the day, but a man suddenly came in looking for the owner!\n")

    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: I tried to tell him we were closed for the day, but he just wouldn't take no for an answer!\n")

    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: He insisted on me giving this letter to you. Whatever he wanted seems really important "
        "so I thought you should take a look at this.\n")

    text_pacing("Holds out hand.\n")

    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Let me read it, please.\n")

    print(". ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁")
    text_pacing(f"""
    \tDear {player_name},
    \n
    \tI hope this letter finds you in good health and standing, because unfortunately I am not.
    \tI am in urgent need of your help. I work as a traveling monster hunter. As you could imagine,  
    \tmy line of work would causes MANY groups of individuals to hold disdain towards me.
    \tOne month ago, I was treking through the forest my way back from a job, when I was attack by a feral werewolf?!
    \tI'm lucky I even made it out alive!
    \tBut I was bitten and of course it was a on FULL MOON... 
    
    \tAnd if I don't want to turn into one of them by the next full moon, I need an antidote!!!
    \tI have been traveling from town to town looking for someone skilled enough to help me when I heard a young couple
    \tspeak of your magical bakery, "Mysterio". I have sent my dear friend to deliver this letter in my place.
    
    \tPlease help me, 
    
    M. Hunter. 
    """, delay=0.05)
    print(". ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁\n")
    pause(1.0)
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: I'm sorry {player_name}, maybe I shouldn't have given it to you yet.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Don't be Mortimer. You were right to bring this letter to me!\n")
    pause()
    text_pacing("You place your feet on the floor.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Thank you for your diligence.\n")
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: I need to get started on this order right away.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: And lucky for Mr. Hunter I know exactly what to do.\n")


def library_scene(name):
    player_name = name
    print(". ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁\n")
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Now that I have my book, I'm sure I can find a spell to fix his curse.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: It should be under Curation: Curse Transformation.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Changed into a frog? No that's not the one...\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: How to turn into a real boy....Yikes\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: OH! Here it is, cures for Monster Bites.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: It says in order to stop the transformation I need to bake a Moonlight Blessed Cake.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: It will require five ingredients and I know exactly where to find them.")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: I need to go to the {BRIGHT_WHITE}Kitchen{RESET}, the {BRIGHT_RED}Potion Lab{RESET}, the {BRIGHT_BLUE}Garden{RESET}, "
                f"the {MAGENTA}Cavern{RESET}, and the {GREEN}Forest{RESET}.")

selection = ["yes", "no"]
def kitchen_scene(name):
    player_name = name
    print("\n. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁\n")
    text_pacing("Entering the kitchen, placing down the Cake Mix, Health Potion, Wolfsbane, Crystal, and  Moss onto the table. \n")
    pause()
    text_pacing("You wash your hands, tie an apron around you body, and gather all of the necessary baking supplies.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Alright! Let's get started.\n")
    pause()
    text_pacing(f"Following the recipe, you start by pouring the {BRIGHT_WHITE}Cake Mix{RESET} into the mixing bowl, next you add the {BRIGHT_RED}health potion{RESET}, two cups of sugar, and a splash of vanilla extract.\n")
    pause()
    text_pacing(f"Setting the bowl to the side, you place the {MAGENTA}Crystal{RESET} and the root of the {BRIGHT_BLUE}Wolfsbane{RESET} on the cutting board.\n")
    pause()
    text_pacing(f"Using your enchanted knife, you chop half of the crystal into smaller gems and mince rest into a fine mixed powder along with wolfsbane root and crystal dust.\n")
    pause()
    text_pacing(f"Then, sprinkling the crystal gems into the bowl you mix well and pour into the pans.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Now, I'll start making the icing while it bakes.\n ")
    pause()
    text_pacing("Carrying the pans over to the magical oven, you place them inside.\n")
    pause()

    print("==============================================================")
    print("✧⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧˙⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧")
    pause()
    print("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
    print("\t𐔌 . ⋮ вαкιиg .ᐟ ֹ ₊ ꒱")
    print(" \t⏔⏔⏔ ꒰ ᧔ෆ᧓ ꒱ ⏔⏔⏔")
    print("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌\n")
    pause()
    print("                 ﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
    print("                        \t Still")
    print("                          \t𐔌 . ⋮ вαкιиg .ᐟ ֹ ₊ ꒱")
    print("                     \t⏔⏔⏔⏔⏔ ꒰ ᧔ෆ᧓ ꒱ ⏔⏔⏔⏔⏔")
    print("                    ﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌\n")
    pause()
    text_pacing("\t \t \t.  .  .   A  N  D  . . .",delay=0.5)
    pause(0.3)
    print("                                              ﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
    print("                                                  \t ദ്ദി ˉ͈̀꒳ˉ͈́ )✧")
    print("                                                     \t ˗ˏˋ 𝐂𝐨𝐦𝐩𝐥𝐞𝐭𝐞 ˎˊ˗")
    print("                                                   ﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌\n")
    pause()
    print("==============================================================")
    print("\n. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁\n")

    text_pacing("Using oven mitts to take the buttery light golden cakes out of the oven. A soft and warm, honeyed vanilla aroma fills the room.\n")
    pause()
    text_pacing("Carefully adding Indigo and White fluffy icing to the cake, "
                "along with swirls and magical symbols around the surface of the cake.\n")
    pause()
    text_pacing(f"Finally for the finishing touch you decorate the cake with {BRIGHT_BLUE}wolfsbane flowers{RESET}.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: It smells so good, I almost wish I was eating this cake.\n")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: But if you did, it would kill you.\n")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: Since the antidote only works on the one infected, it would be poisonous to you.\n")
    pause()
    text_pacing("Turning around, you see him hopping into the kitchen.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: That's correct Mortimer. I was beginning to wonder where you went off too.\n")
    pause()
    text_pacing(f"{BLUE}{ITALIC}({player_name} look so tired...I knew I should have waited to show them that letter.){RESET}\n")
    pause()
    text_pacing("Flying over to you, he lands on your outstretched arm looking worried.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Of course, I wouldn't actually eat it. It was only a thought.\n")
    pause()
    text_pacing("You tell him while petting his head to pacify his worries. He looks somewhat soothed now.\n")
    pause()
    text_pacing("Opening the grimoire, you flip to Curation of Werewolf Bites and read the very last step.")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Now, the last thing the book says to do is to charm the cake with the Sacred Moon Enchantment\n")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: Hey {player_name}! Do you think I can assist this time with the spell?\n")
    pause()

    print("==============================================================")
    print("✧⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧˙⋅.˳˳.⋅ॱ˙ ˙ॱ⋅.˳˳.⋅ॱ˙ ˙ॱᐧ.˳˳.⋅ ˙✧")
    text_pacing("Make your choice: \"Yes\" or \"No\"\n")

    user_selection = input("Enter: ").lower()
    print("==============================================================\n")
    if user_selection == "yes":
        print(". ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁\n")
        text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Yes, you can help but first you must watch and listen very carefully okay.")
        pause()
        text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: This is a complex spell but I believe we can do it.")
        pause()
        text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: I'll do my best!!! Thank you so much {player_name} for trusting me! ")
        pause()
        text_pacing("Mortimer is overjoyed. He feels determined.\n")

    elif user_selection == "no":
        print(". ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁\n")
        text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Hmm...this is a really complex spell.. I don't know if you are ready yet.")
        pause()
        text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Sorry Mortimer, after we practice some more with spellbinding...next time okay?")
        pause()
        text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: Okay {player_name}...")
        text_pacing("Mortimer is sad. He feels unreliable.\n")

    text_pacing(f"Grabbing some {GREEN}moss{RESET}, you create a small circle around the cake on the table and sprinkle a few herbs and salt on it as well.\n")
    text_pacing("Looking back at the opened book, you placed the raven on the table and prepare to read the spell again.\n")
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: By the light of the silver sphere,\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Wash away the venom here.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Hold the human, bind the beast,\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Seal the cure within this feast.\n")
    pause()

    print("==============================================================")
    pause()
    print(f"{BLUE}The Blessed Moonlight Cake begins to hum with magic.{RESET}⋆⭒˚.⋆")
    pause()
    print("==============================================================\n")
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: That's the complicated spell?!\n")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: It's so simple that even a baby could do it.\n")
    pause()
    text_pacing("Mortimer thought to himself brimming with insecurity.\n")
    pause()
    text_pacing(f"Let alone a BIRD! Its all my fault {player_name} is overworking themselves.\n")
    pause()
    text_pacing("I need to step up and show them I am dependable too.\n")
    pause()
    text_pacing("Circling you hand over the cake, you chant again\n")
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: By the light of the silver sphere,\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Wash away the venom here.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Hold the human, bind the beast,\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Seal the cure within this feast.\n")
    pause()
    print("==============================================================")
    pause()
    print( f"{CYAN}The Blessed Moonlight Cake begins to shine brightly!{RESET}⋆⭒˚.⋆")
    pause()
    print("==============================================================\n")
    pause()
    text_pacing(f"{BLUE}{ITALIC} SQUAWK NOW'S MY CHANCE!{RESET}\n")
    pause()
    text_pacing(f"Rushing over, Mortimer bumps into {player_name} and pushes {player_name} out of the way.\n")
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: By the-OUCH?!\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}:MORTIMER??? WHAT ARE YOU DOING?!\n")
    pause()
    text_pacing(f"Flying in place, between {player_name} and the cake the raven yells:")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: BY THE LIGHT OF THE SEVERED SPHERE,\n")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: RISE AND WAKE THE VENOM HERE.\n")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: BLEND THE HUMAN, BLEED THE BEAST,\n")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: WAKE THE HUNGER WITHIN THE FEAST!\n")
    pause()

    print("==============================================================")
    pause()
    print(f"{RED}The cake bursts into an explosion of light,covering the{RESET}")
    print(f"{RED}kitchen in dark purple and red smoke{RESET}.⋆⭒˚.⋆")
    pause()
    print("==============================================================\n")
    pause()
    text_pacing("Fanning your hand through the air as some of the smoke dissipates, you stand up in a coughing fit.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: *COUGH* Mortimer where are you? Are you okay?\n")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: I'm over here...\n")
    pause()
    text_pacing("Quickly you go over to check and search him for any injuries and burnt feathers.\n")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: I'm okay...I think?\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: You're lucky you are even alive. What were you thinking doing something like that?\n")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: Y-you're not mad at me?\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: OH no! I'm fuming right now. But I will have to think of a proper punishment later.\n")
    pause()
    text_pacing("Standing up with Mortimer safely in your arms you see that all of the smoke has cleared you walk to the Library.\n")
    pause()
    text_pacing("Gently you place him on his bed to rest.\n")
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: As for now, I and just happy your safe.\n")
    pause()
    text_pacing(f"{BLUE}{BOLD}Mortimer{RESET}: And the cake too right! Now that I finished the spell for you, we can finally rest, right?\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: ...What do you mean you finished the spell-\n")
    pause()
    text_pacing("Suddenly a series of noises of thrashing and banging irrupted from the kitchen.\n")
    pause()
    text_pacing("Sounds of shattering and wood splintering boomed throughout the house before a terrifying roar was heard.\n")
    pause()
    text_pacing("Racing back into the kitchen you find the room completely destroyed.\n")
    pause()
    text_pacing("Slowly walking deeper inside you see broken dishes shattered and furniture torn to pieces all over the ground.\n")
    pause()
    text_pacing("As you take another step you feel something slimy under your shoe. Lifting you foot in disgust you notice it looks like think purple slobber.\n")
    pause()
    text_pacing("Frantically, you look for the cake but it was no where to be found \n")
    pause()
    text_pacing("You do see huge long claw marks craved into the wall and floor, leaving a trail towards the half open cellar door.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: What could have possibly done all of this?\n")
    pause()
    text_pacing("Walking closer to the door, you begin to hear strange sounds of movement and a deep snarl.\n")
    pause()
    text_pacing("Nervously, you swallow hard.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}:..Mortimer...What have you done?{RESET}\n")


def climax_scene():
    print("==============================================================")
    text_pacing(f"\nA cold, dark, dimly lit room illuminated by a lantern in the center.\n")
    text_pacing("Barrels of wine, rare elixirs, and hazardous cursed drinks are stored here.\n")
    text_pacing(f"As you enter inside, you faintly smell something {RED}sweet...{RESET}\n")
    text_pacing("Descending down the stair you cast a lumination spell. An orb of light appears in your hand.\n")
    pause()
    text_pacing("Slowly, you walk deeper into the cellar to investigate.\n")
    pause()
    text_pacing("You sense something moving amongst the shadows.\n")
    pause()
    text_pacing("You hear gnawing noises coming from near a stack of wine barrels and cursed bottles .\n")
    text_pacing("Should I check here?\n")




def bad_end(name):
    player_name = name
    text_pacing("You shine the orb to get a better look. As you quietly move, you notice the pools of red wine on the ground.")
    pause()
    text_pacing("The closer you are, the louder the sounds of gobbling becomes and the breaking of wood.\n")
    text_pacing("Right as you're about the peak behind the barrels, the noise suddenly stops...\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: That's odd...I know I heard something over here.\n")
    text_pacing("But before you could take another step, two sharp claw grabs a hold of you!\n ")
    text_pacing(" CRunCh cRUncH...you are eaten in one bite.\n")
    pause()



def good_route(name):
    player_name = name
    print(". ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁. ݁₊ ⊹ . ݁˖ . ݁\n")
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Sounds like a rat has gotten in here.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: I should keep looking around...\n")
    pause()
    text_pacing("You don't think much of it, but you can't shake the feeling of being watch.\n")
    pause()
    text_pacing("As you begin to pass by the barrels, you feel your heart begin to race\n")
    pause()
    text_pacing("Immediately a sickeningly sweet and rancid heavy scent floods the air.")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Something isn't right!?\n")
    pause()
    text_pacing("You continue walking further into the cellar. As the stench worsen, you begin to feel nauseous.")
    pause()
    text_pacing("Looking around you see emptied cursed drinks and poisonous elixirs lying on the ground.\n")
    pause()
    text_pacing("Bending down to pick up the container, you come to the conclusion something has drunken all of them.\n")
    pause()
    text_pacing(f"{RED}{BOLD}Suddenly, a horrid and uncanny monster advances to attack you from behind!{RESET}\n")
    pause()
    text_pacing(f"{RED}{BOLD}Hearing the sudden noise you look behind you to see it raising its sharp claws to slash you!{RESET} \n")
    pause()
    text_pacing(f"Quickly {player_name} jumps out of reach but is knocked over. The orb has been dropped.")
    text_pacing(f"{RED}{BOLD}Instantly shining the light on the anomaly, it backs away from the light as you notice the thick rubbery cake-like blueish skin.\n")
    pause()
    text_pacing(f"Patches of mold, moss, and roots tangled around its body and sharp claws. Random flowers of wolfsbane created poisonous puddle onto the floor.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: I-IS THAT... THE CAKE?!")
    pause()
    text_pacing(f"{RED}{BOLD}The evil cake screeches, lunges at you again baring his sharp teeth!{RESET}")
    pause()
    text_pacing("Attempting to dodge it you cast a flash of light. Blinding it temporarily.\n")
    pause()
    text_pacing("Howling in agony, the creature doesn't catch you. Still it attempts to claw at you and slashes your arm.\n")
    pause()
    text_pacing("You yelp in pain and run towards the exit!\n")
    pause()
    text_pacing("While running away, you hear the aggressive heavy movement chasing behind you.")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: I HAVE TO ESCAPE!!!")


def ritual_scene(name):
    player_name = name
    text_pacing("Entering the shine, you quickly wrap and clean your arm using the emergency herbs and tonics.\n")
    pause()
    text_pacing("BAM BAM BAM! The evil monster mercilessly breaks down the cellar door. Sounds of its rampage echoes in the halls.\n")
    pause()
    text_pacing("Hastily lighting the candles and rummage through you artifacts you grab moon water and silver-infused sugar.\n ")
    pause()
    text_pacing("Laying everything out in front of the shrine you grabbed a chalk and begin drawing a magical circle.\n")
    pause()
    text_pacing("You hear it getting closer by the second.\n")
    pause()
    text_pacing("Completing the circle and adding the silver-infused sugar just in time as the monster bursts into the room.\n")
    pause()
    text_pacing(f"{player_name} stood in front of the circle as the the evil cake hungrily charged towards you.\n")
    pause()
    text_pacing("Stepping inside of the circle and trapping itself, the malicious beast's claw almost reaches your neck until it abruptly stops.\n")
    pause()
    text_pacing("Quickly you grabbing moon water you splash it on the creature causing it to scream in agony.\n")
    pause()
    text_pacing("Holding the grimoire in the air, you find a spell that that will end this disaster! \"The Lunar Restoration Spell\"")
    pause()
    text_pacing("Raising your hands towards the it, you begin your enchantment: ")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Flesh to flour, frost and bone,,\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Tame the wild and claim your own.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Purge the malice, calm the bite,\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Bless this bread with silver light.\n")
    pause()
    text_pacing("You watch as the monster howls as it compulsively twists in anger to escape its fate.\n")
    pause()
    text_pacing("A powerful great blast of light surges within the circle, transforming the monstrous mouth and claws back into standard frosting")
    text_pacing("leaving a perfectly safe, glowing cake ready to cure the werewolf bite.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: Its finally over...")
    pause()
    text_pacing("After talking a moment to catch your breath, you pick up the, thankfully, less alive cake and begin walking back to the kitchen.\n")
    pause()
    text_pacing("Using a reversal spell you fix all of the damages to your home and kitchen.\n")
    pause()
    text_pacing("Assessing more the damage, you cry inside thinking of everything you'll have to replace more of the rarer items.\n")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: I Swear I'll NEVER Bake Another Cake AGAIN!!!!\n")
    pause()
    text_pacing("Exhausted, you place the cake on the newly fixed counter and remind yourself to package it later in the morning.\n")
    pause()
    text_pacing("Another order completed at the cost of your sanity but nonetheless done!")
    pause()
    text_pacing(f"{CYAN}{BOLD}{player_name}{RESET}: I think I'll be taking the rest of the week off...\n")












