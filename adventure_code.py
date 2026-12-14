import random
age=1
dist=0
gold=0
mana =0
mage=False
bag= []
seen = []
talk= [
    'elf: "humans are interesting. you spend little time alive, yet keep searching."',
    'player: "who was himmel?" elf: "i have not heard that name in a long time."',
    'player: "why do you travel?" elf: "there are still many spells i have not seen."',
    'elf: "small moments are often the ones worth remembering."',
    'player: "will you travel forever?" elf: "i have plenty of time to decide."'
]
elem=["fiery ","magical ","windswept ","dark ","dry ","icy ","dead "]
land= ["cave","ravine","mountain","desert","forest","grasslands","lake"]
loot =["ancient mana crystal","dwarven axe","healing potion","old spell book",
        "necklace","magic stone", "warrior armor","ancient map","wind crystal",
        "fire crystal", "frozen pendant", "mysterious key"]
folk = ["dwarf","merchant","traveling mage","human","villager","blacksmith",
        "traveling elf","lost adventurer","old man","young traveler"]
jobs =["find their friends","deliver a letter","find a lost item","collect rare plants",
        "fix a wagon","check an old house","find a missing animal","walk to the next town",
        "gather supplies", "find an old ruin"]
def biome():
    return random.choice(elem)+random.choice(land)
def years(n):
    """Yeah i used ai to help with this part it was to much"""
    global age
    for i in range(n):
        age += 1
        print("your age is now",age)
        if random.randint(1, 100) <= 15 and len(seen) < len(talk):
            line = random.choice([x for x in range(len(talk)) if x not in seen])
            print(talk[line])
            seen.append(line)
def item():
    found=random.choice(loot)
    bag.append(found)
    print("you found:",found)
def quest():
    global gold,mana
    print("a",random.choice(folk),"needs you to",random.choice(jobs))
    print("1: elf helps  2: do it yourself  3: leave")
    pick =input("choose:")
    if pick=="1":
        years(1)
        if random.randint(1,100)<=90:
            pay=random.randint(20, 100)
            gold+=pay
            print("the elf did it. you get",pay,"gold.")
        else:
            print("the elf could not finish the job.")
    elif pick=="2":
        if mage:
            print("1: zoltrack (20 mana)  2: mana shield (15 mana)  3: no magic")
            move=input("choose:")
            cost=20 if move=="1" else 15 if move=="2" else 0
            if move not in ["1","2","3"] or mana<cost:
                print("not enough mana or wrong choice.")
                return
            mana-=cost
        else:
            print("1:axe sweep  2:parry  3:no skill")
            move=input("choose: ")
            if move not in ["1","2","3"]:
                print("wrong choice")
                return
        if random.randint(1,100)<=70:
            pay=random.randint(20,100)
            gold+=pay
            print("you did the job and got",pay,"gold")
        else:
            print("you could not finish the job")
    else:
        print("you leave the person")
def meet():
    global gold,mana
    who = random.choice(["mage", "dwarf", "merchant", "elf"])
    print("you meet a",who+".")
    if who == "mage":
        if mana>=50:
            mana-= 50
            gold+=60
            print("you fix a spell and get 60 gold.")
        else:
            print("you need 50 mana.")
    elif who =="dwarf":
        if not mage:
            bag.append("dwarven axe")
            print("you fix the forge and get an axe")
        else:
            print("the dwarf needs a warrior")
    elif who=="merchant":
        if "ancient mana crystal" in bag:
            bag.remove("ancient mana crystal")
            gold+=100
            print("you sell a crystal for 100 gold.")
        else:
            print("the merchant needs a mana crystal.")
    elif "old spell book" in bag:
        bag.remove("old spell book")
        bag.append("ancient spell")
        print("the elf teaches you an ancient spell.")
    else:
        print("the elf wants an old spell book.")
def fight(big):
    global gold, mana
    cost = 30 if big else 20
    chance= 60 if big else 70
    prize =50 if big else 20
    loss = 20 if big else 10
    print("a big enemy appears." if big else "a danger blocks your path.")
    print("1: fight  2: ask the elf  3: run")
    pick = input("choose: ")
    if pick=="1":
        if mage:
            if mana <cost:
                print("not enough mana. you get away.")
                return
            mana-= cost
        if random.randint(1, 100)<=chance:
            gold+=prize
            print("you win and get",prize,"gold.")
        else:
            gold = max(0,gold -loss)
            print("you get away but lose",loss,"gold.")
    elif pick =="2":
        years(1)
        print("the elf helps you escape.")
    else:
        gold = max(0,gold-loss)
        print("you run and lose",loss,"gold.")
def storm(place):
    global gold,mana
    bad = ["flood","thunderstorm"]
    if "fiery" in place:
        bad=["volcano","wildfire"]
    if "icy" in place:
        bad=["blizzard", "avalanche"]
    if "windswept" in place:
        bad=["windstorm", "sandstorm"]
    if "dry" in place:
        bad=["drought", "sandstorm"]
    if "magical" in place:
        bad =["mana storm", "magic quake"]
    if "dark" in place or "dead" in place:
        bad= ["earthquake", "dangerous storm"]
    print("a", random.choice(bad), "starts!")
    print("1: find shelter  2: ask the elf  3: keep going")
    pick = input("choose: ")
    if pick=="1":
        if random.randint(1, 100)>80:
            gold = max(0,gold-10)
            print("you lose 10 gold while finding shelter.")
        else:
            print("you stay safe.")
    elif pick =="2":
        years(1)
        if random.randint(1,100)>90:
            mana = max(0, mana - 10)
            print("the elf helps, but you lose 10 mana.")
        else:
            print("the elf gets you to safety.")
    elif random.randint(1, 100) <= 50:
        item()
    else:
        gold = max(0, gold - 20)
        print("you lose 20 gold.")
def stats():
    print("class:", "mage" if mage else "warrior", "age:", age)
    print("miles:", dist, "gold:", gold, "mana:", mana)
    print("bag:", *bag)
def go():
    global dist, gold
    while age <90 and dist < 10000:
        left =biome()
        right= biome()
        print("road splits: 1:", left, "2:", right)
        print("3: pay 10 gold to go 500 miles")
        pick = input("choose: ")
        miles=100
        if pick=="3" and gold>=10:
            gold-=10
            dist+=500
            place=random.choice([left, right])
            print("you paid 10 gold and went 500 miles.")
        else:
            place=right if pick=="2" else left
            if pick=="3":
                print("not enough gold. you take the left path.")
            else:
                side = "right" if pick=="2" else "left"
                print("you take the",side,"path.")
        dist += miles
        years(miles // 100)
        event = random.randint(1, 100)
        if event <= 15:
            quest()
        elif event <= 25:
            fight(False)
        elif event <= 35:
            meet()
        elif event <= 45:
            fight(True)
        elif event <= 60:
            print("you search the", place)
            if random.randint(1, 100) <= 70:
                item()
            else:
                print("you find nothing.")
        elif event <= 70:
            storm(place)
        else:
            print("nothing happens. you keep going.")
        stats()
    if age >= 90:
        print("your journey ends at age 90.")
    if dist >= 10000:
        print("you reached aerule in the heavens!")
def start():
    global mage, mana
    print("1: mage  2: warrior")
    while True:
        pick = input("choose: ")
        if pick == "1":
            mage = True
            mana = 150
            break
        elif pick == "2":
            mage = False
            mana = 50
            break
        else:
            print("pick 1 or 2.")
    print("at age 9, yore mentor dies.")
    print("an elf invites you to adventure aerule.")
    years(8)
    go()
start()