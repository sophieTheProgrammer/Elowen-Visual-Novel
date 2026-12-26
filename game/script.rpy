# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Elowen")
define r = Character("Rohan")
define d = Character("Derran")
define n = Character("")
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

    show rohan at right

    # These display lines of dialogue.

    n "Derran nervously looks back and forth, before presenting his steSSak."
    d "is it okay?"

    show rohan crossed

    r "Let me see."
    n "Rohan cuts out a piece, and slowly chewing it."
    n "Rohan slams his fork down."
    show rohan
    r "This is oversalted, and lacks any other flavor. And it's hopelessly overcooked."
    d "oh ok.."
    d "is there anything I can do to make it better?"

    # This ends the game.

    return
