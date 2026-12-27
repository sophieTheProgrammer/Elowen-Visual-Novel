# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Elowen", color="#d4be44")
define r = Character("Rohan", color="#5fa953", image="rohan")
define d = Character("Derran", color="#ffffff", image="derran")

label start:

    scene bg kitchen

    "Derran nervously looks back and forth, before mustering up the courage to tap Rohan on the shoulder."
    show derran at left
    "It's his first day on the job."    
    d "Can you try this?"
    "Derran offers the freshly cooked steak he's holding."
    show rohan at right
    r "Let me see."
    "Rohan cuts out a piece, and slowly chewing it."
    menu:
        "Tell Derran that it's horrible.":
            r crossed "This dish is horrible."
            show derran embarrased
            r "I don't think anyone would want to eat this."
        "Try to tell him nicely.":
            r crossed "This dish is horrible."
            r "I don't think anyone would want to eat this."
            show derran embarrased
            r "(Oops.)"
            r "(It tasted horrible anyway.)"

            r "I don't think we should bring it out."
    show derran
    
    "He leaves barely touched piece of steak on the counter."
    
    r @ blinked "This isn't going to win anything...)"    
    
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
