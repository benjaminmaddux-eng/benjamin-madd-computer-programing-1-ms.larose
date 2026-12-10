import random
distance=0
money=0
age=1
mana=0
inventory=[]
usedio=[]
dialogues = [
    """Elf: "Humans are interesting. You spend so little time alive,
yet you're always searching for something." """,
    """Player: "Who was Himmel?"
Elf: "That name I haven't heard spoken for a long time." """,
    """Elf: "A thousand years is a long time for humans.
For me, it was barely enough to forget a name." """,
    """Player: "Can you help with anything?"
Elf: "I found a spell that makes rocks look a little warmer,
but I haven't found a use for it." """,
    """Player: "If you are so old, what did you even do?"
Elf: "My last party traveled these lands long before your time." """,
    """Player: "Did you enjoy traveling with your last party?"
Elf: "I suppose I did. Although I didn't realize it at the time." """,
    """Elf: "Humans always seem to be in a hurry.
I wonder where they think they are going." """,
    """Player: "Do you remember your old party?"
Elf: "Of course. Some memories never really disappear." """,
    """Player: "Why do you travel so much?"
Elf: "There are still many spells I haven't seen." """,
    """Elf: "Sometimes the smallest moments are the ones worth remembering." """,
    """Player: "Are you going to keep traveling forever?"
Elf: "Perhaps. I have plenty of time to decide." """,
]
biolement=["firey","magical","windsweeped","dark","dry","icy","dead"]
biostruc=["cave","ravine","mountan","dessert","forest","grasslands","lake"]
items=["ancient mana crystal", "dwarven axe", "healing potion",
        "old spell book", "necklace", "magic stone",
        "warrior armor", "ancient map", "wind crystal",
        "fire crystal", "frozen pendant", "mysterious key"]
frind=["dwarf", "merchant", "traveling mage", "human", "villager",
        "blacksmith", "traveling elf", "lost adventurer", "old man",
        "young traveler"]
reqest=[ "needs help finding his friends",
        "wants you to deliver a letter",
        "needs help finding a lost item",
        "wants you to collect rare plants",
        "needs help repairing a wagon",
        "wants you to investigate an abandoned house",
        "needs help finding a missing animal",
        "wants you to escort them to the next town",
        "needs help gathering materials",
        "wants you to find an old ruin"]
def request():
    return random.choice(reqest)
def friend():
    return random.choice(frind)
def reward():
    return random.choice(items)
def biostru():
    return random.choice(biostruc)
def bioele():
    return random.choice(biolement)
def randlore(diolis):
    return random.choice(diolis)
def ageing():
    age=age+1
    print(f"your age is {age}")
    lor=random.randint(1,100)
    if lor <= 15:
        print(randlore(dialogues))
print("chose your class: 1 for mage and 2 for warrior: ")
while True:
    clas=(input("chose your class: "))
    if clas == "1":
        print("you chose mage")
        print("you start with 150 mana and a basic spellbook.")
        print("your skills are Mana Shield and Zoltrack.")
        mana=150
        clas="M"
        break
    if clas == "2":
        print("you chose worrior")
        print("you start with 50 mana and basic warrior training.")
        print("your skills are Parry and Axe Sweep.")
        mana=50
        clas="W"
        break
    else:
        print("thats not a option")
age=9
print("at the age 9 a elf your mentor dies and a elf invites you to venture to arule a place in the heavens")
