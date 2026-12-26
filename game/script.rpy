# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Elowen", color="#d4be44")
define r = Character("Rohan", color="#5fa953")
define d = Character("Derran", color="#ffffff")
define textbox_ratio = gui.textbox_height / config.screen_height

# The game starts here.

label start:
    $ renpy.log(textbox_ratio)
    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg kitchen
    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.


    # These display lines of dialogue.

    "Derran nervously looks back and forth, before mustering up the courage to tap Rohan on the shoulder."
    
    "It's his first day on the job."    
    
    d "Can you try this?"
    
    show rohan at right

    "Derran offers the freshly cooked steak he's holding."

    show rohan crossed

    r "Let me see."
    "Rohan cuts out a piece, and slowly chewing it."

    menu:
        "Tell Derran that it's horrible.":
            r "This dish is horrible."
            r "I don't think anyone would want to eat this."
        "Try to tell him nicely.":
            r "This dish is horrible."
            r "I don't think anyone would want to eat this."

            r "(Oops.)"
            r "(It tasted horrible anyway.)"

            r "I don't think we should bring it out."
    
    "He leaves barely touched piece of steak on the counter."
    
    show rohan blinked
    
    r "(This isn't going to win anything...)"    
    
    show rohan
    d "oh ok.."
    d "is there anything I can do to make it better?"

    r "Try salting it less."

    d "thanks, sir."

    r "What are you waiting for?! Go make another one. Customers are waiting."
    # This ends the game.


    # Change Scene.

    "After a long day, Rohan takes the now cold take into the alleyway."

    "He dumps it out derisively, "

    r "(People these days can't cook to save their life.)"

    return
