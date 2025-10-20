### Output ###
# use the print() thingy to display text or smth like that
print()

# you can say text using "" or '' or print integers like 1+1 w/o the '' or "" (print(1+1) will print 2 just remember that you dumb-dumb)
print('String')
print(1+1)

# use the comma ',' to separate things in the print() thingy
# it will just use spaces to separate things like normal people but we can FORCE it to use something else
# the sep='blahblahblah' thing
print('String', 100+3)
print('String', 100+3, sep='-')

# use \ to insert the special thingies and fix you're dumb "" character errors or use \n to break your line like a kit kat bar
print("Now you can do this: \"sdhmvvklfjkbhlasrbgfuipbgrhybuoagyuigafhdsukaghuigrhe\". Coolio.\n\\n \nCool line break bro.")

# you know \n right
# print() always do the \n thing normally but you can start an ending argument to not do that
print("Line 1\nLine 2\nLine 3")
print("This line should be below Line 3.")

print("Line 1", end="-")
print("This line should be next to Line 1.")

### Variables ###
# to collect the users information, buy it off the dark we- oh i mean use variables
# variables can have an numbers, letter to you mom, and underscore. MUST START WITH LETTER OR UNDERSCORE NO LIKE IF FOR DEF OR MORE I
# FORGOT! also caps means dif variables

Bar = "Im am Bar. "
barbutinlowercase = "i am barbutinlowercase. "
print(Bar, barbutinlowercase, "CaPiTaLiZaTiOn MaTtErS!1!!!!!1!1111!!")

# but f before the '' "" things to put the variables in the thing
#f you can also put numbers too in there but always use {} things if you do use the f thing
Word = 'Even though this variable is called "Word", it is more than a word.'
print(f'Here\'s a variable called Word: {Word} Pretty funny right?')
print(f"Yo look at me do some math real good! 9 + 10 = {9+10}. Amirite? No, no? What, of course I'm right! CHAT GPT DID MY HOMEWORK!!!")

# press enter to keep everything on screen. useful if you want to see everything on screen
print("Pnueminoultramicroscopicsilicavolcanoconiosis Pnueminoultramicroscopicsilicavolcanoconiosis Pnueminoultramicroscopicsilicavolcanoconiosis Pnueminoultramicroscopicsilicavolcanoconiosis Pnueminoultramicroscopicsilicavolcanoconiosis Pnueminoultramicroscopicsilicavolcanoconiosis")
# how did i spell that word and almost get it first try? anyway see how L O N G it is? thats so long for no reason! so if this happens...
# press enter bruh its tht easy
# steps to pressing enter mid print statement
# 1. write something
# 2. press enter before it goes off screen
# 3. continue writing
# 4. repeat

# do it like this:
print("Pnueminoultramicroscopicsilicavolcanoconiosis"
      " Pnueminoultramicroscopicsilicavolcanoconiosis"
      " Pnueminoultramicroscopicsilicavolcanoconiosis"
      " Pnueminoultramicroscopicsilicavolcanoconiosis"
      " Pnueminoultramicroscopicsilicavolcanoconiosis"
      " Pnueminoultramicroscopicsilicavolcanoconiosis") # now you can see everything and no one will ever know genius u r
# but wait a minute... it looks bad in the terminal bc YOU STILL HAVE TO SCROLL.
# add \n and itll be alright

# do it like this:
print("Pnueminoultramicroscopicsilicavolcanoconiosis\n"
      "Pnueminoultramicroscopicsilicavolcanoconiosis\n"
      "Pnueminoultramicroscopicsilicavolcanoconiosis\n"
      "Pnueminoultramicroscopicsilicavolcanoconiosis\n"
      "Pnueminoultramicroscopicsilicavolcanoconiosis\n"
      "Pnueminoultramicroscopicsilicavolcanoconiosis\n")
# now you can see everything in here and in terminal and everyone will ever know genius u r

### Input ###
# to get the info of our beloved users, is the input() function
# input() it like print but with an extra step, the user *gasp* has to do something!
# then press enter or whatever
input('PRESS ENTER DO IT NOW!!!!!!!!!!!!!!!')

# like print() input() willn't use the line break character to show a new line after you did a new line in the code so do \n yourself
# you also have to be a data broker or else nothing will have be stored
input('Coke or Pepsi\n')
input('HAHA YOU THOUGH THAT\'D DO ANYTHING YOU IDIOT')
response = input('Ok now you type which one\n')
print(f'thanks for your response of {response}, although I don\'t care.')

# numbers will act as string cheese so they won't add up like normal! 1+1 = 11 idiot!
# also int() will actually do the number thingy
num1 =input('do the number thingy 1 here thingy NO COMMA\n')
num2 =input('uh do the same thing but the second one uhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh\n')
print(f'haha {num1} + {num2} isn\'t {num1 + num2}! it\'s', int(num1) + int(num2))