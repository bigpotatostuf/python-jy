import pyfiglet
import sys
import random

allfonts = pyfiglet.FigletFont.getFonts()

if len(sys.argv) == 1:
    text = input()
    randomnum = random.randint(0, len(allfonts) - 1)
    print(pyfiglet.figlet_format(text, font=allfonts[randomnum]))
    
elif len(sys.argv) == 3:
    if sys.argv[1] in ['-f', '--font'] and (sys.argv[2] in allfonts):
        text = input()
        print(pyfiglet.figlet_format(text, font=sys.argv[2]))
        
    else:
        sys.exit("Invalid Usage")
        
else:
    sys.exit("Invalid Usage")