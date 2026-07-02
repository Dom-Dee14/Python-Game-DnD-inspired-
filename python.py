import random

inventory = {}
shop = {
    "1": {"cost": 30, "attack boost": 5, "spell boost": 0, "heal boost": 0, "instant heal": 0},
    "2": {"cost": 30, "attack boost": 0, "spell boost": 5, "heal boost": 0, "instant heal": 0},
    "3": {"cost": 20, "attack boost": 0, "spell boost": 0, "heal boost": 5, "instant heal": 0},
    "4": {"cost": 5, "attack boost": 0, "spell boost": 0, "heal boost": 0, "instant heal": 5}
}

def introduction():
    print("===== Hello! =====")
    name = input("What is your name?\n").title()
    print(f"Thats a cool name {name}!")
    status = input("\nPick one:\nWarrior\nMage\nor Bard?\n").strip().lower()
    while not status in ["warrior", "mage" , "bard"]:
        status = input("\nInvalid answer\nPick one of these:\nWarrior\nMage\nBard?\n").strip().lower()
    print(f"Welcome, {name} the {status.title()}!")
    return status.title(), name

def questions(name):
    answer = input(f"\nWhat would you like to do {name}?\nWould you like to:\n1. Sleep\n2. Hunt\n3. Buy\n4. Sell?\n\nType quit to leave\n").strip().lower()
    while not answer in ["sleep", "hunt", "buy", "sell", "1", "2", "3", "4", "quit"]:
        answer = input("\nInvalid input.\nWould you like to:\nSleep\nHunt\nBuy\nSell?\n").strip().lower()
    return answer

days = 0

def activities(activity, stats, health, monsters, money, hunting):
    if activity == "sleep" or activity == "1":
        if not hunting == 0:
            global days
            days += 1
            health += stats["Heal"]
            hunting = 0
            print(f"\nNew Day\nDay count = {days}")
        else:
            print(f"\nWhy don't you go hunting today?\n")
    elif activity == "hunt" or activity == "2":
        if hunting <= 5:
            hunting += 1
            creatures = ["goblin", "goblin", "goblin", "goblin", "goblin king"]
            monster = random.choice(creatures)
            monstats = monsters[monster].copy()
            monstats["Health"] = random.randint(monstats["Health1"], monstats["Health2"])
            print(f"\nFound wild {monster}.\nIt has {monstats["Health"]} health.")
            print(f"You have {health} health")
            while health > 1 and monstats["Health"] > 1: 
                action = input("\nWould you like to:\n1. Attack\n2. Spell\n3. Heal\n4. Flee\n").strip().lower()
                if action == "flee":
                    break
                while not action in ["attack", "spell", "heal", "flee", "1", "2", "3", "4"]:
                    action = input("\nInvalid Input\nWould you like to:\nAttack\nSpell\nHeal\nFlee\n").strip().lower()
                    if action == "flee" or action == "4":
                        break
                if action == "flee":
                    break
                if action == "attack" or action == "1":
                    if monstats["Health"] < 1:
                        monstats["Health"] = 0
                    monstats["Health"] -= stats["Attack"]
                    print(f"\n{monster} has {monstats["Health"]} health left")
                elif action == "spell" or action == "2":
                    if monstats["Health"] < 1:
                        monstats["Health"] = 0
                    monstats["Health"] -= stats["Spell"]
                    print(f"\n{monster} has {monstats["Health"]} health left")
                elif action == "heal" or action == "3":
                    health += stats["Heal"]
                    print(f"\nYou now have {health} health")
                if monstats["Health"] < 1:
                    monstats["Health"] = 0
                    break
                health -= monstats["Attack"]
                print(f"\nThe {monster} attacks you")
                print(f"You have {health} health left")
            if monstats["Health"] < 1:
                print(f"You succesfully defeated a {monster} and gained a {monstats["Item"]} worth ${monstats["Item Worth"]}.")
                if monstats["Item"] in inventory:
                    inventory[monstats["Item"]] += monstats["Item Worth"]
                else:
                    inventory[monstats["Item"]] = monstats["Item Worth"]
                print(f"Your inventory contains:\n{inventory}")
            else:
                if action == "flee":
                    print(f"\nYou abbandoned your fight with the {monster}.\nYou have {health} health left.\n")
        else:
            print("You have been out hunting too many times and are worn out.\nYou can still buy and sell things\nIf you would like to go hunting again, please sleep.\n")
    elif activity == "sell" or activity == "4":
        items = []
        for i, item in enumerate(inventory, start=1):
            items.append(f"{i}. {item} (${inventory[item]})")
        item_names = list(inventory.keys())
        print(f"\nYou have ${money}")
        while not inventory == {}:
            item_names = list(inventory.keys())
            selling = input(f"\n{'\n'.join(items)}\nWhat would you like to sell?\nPut quit if you would like to go back\n").strip().lower()
            if selling == "quit":
                break
            while not selling.isdigit() or not int(selling) in range(1, len(item_names) + 1):
                selling = input(f"\nInvalid\nYou have {items} in your inventory.\nWhat would you like to sell?\nPut quit if you would like to go back\n").strip().lower()
                if selling == "quit":
                    break
            if selling == "quit":
                break
            item = item_names[int(selling) - 1]
            money += inventory[item]
            del inventory[item]
            print(f"\nYou have ${money}")
        print("\nNothing left to sell")
    elif activity == "buy" or activity == "3":
        while money > 0:
            print(f"\nYou have ${money}\nYou can buy:\n1. galdan sword for $30\n2. wand of allago for $30\n3. potion of allago for $20\n4. bandages for $5\nPut quit to leave\n")
            buying = input("What would you like to buy?\n").strip().lower()
            if buying == "quit":
                break
            while not buying in shop:
                buying = input("\nInvalid input\nWhat would you like to buy?\n").strip().lower()
                if buying == "quit":
                    break
            item = shop[buying]
            if money >= item["cost"]:
                money -= item["cost"]
                if buying == "4":
                    health += stats["Heal"]
                    print(f"You now have {health} health")
                else:
                    stats["Attack"] += item["attack boost"]
                    stats["Spell"] += item["spell boost"]
                    stats["Heal"] += item["heal boost"]
                    print(f"\nYour new stats are:\n{stats}")
                print(f"\nPayment Completed!\nYou have ${money} left")
            else:
                print("Insufficient funds")
                break
    return health, money, stats, hunting


strengths = {
    "Warrior": {"Attack": 15, "Spell": 5, "Heal": 10},
    "Mage": {"Attack": 10, "Spell": 15, "Heal": 5},
    "Bard": {"Attack": 5, "Spell": 10, "Heal": 15},
}

monsters = {
    "goblin": {"Attack": 10, "Health1": 40, "Health2": 50, "Item": "goblin skull", "Item Worth": 10},
    "goblin king": {"Attack": 20, "Health1": 50, "Health2": 70, "Item": "king goblin skull", "Item Worth": 25}
}

health = 100
hunting = 0
status, name = introduction()
stats = strengths[status]
money = 0
leave = False
print(f"\nHere are your stats: {stats}")

while True:
    activity = questions(name)
    if activity == "quit":
        break
    health, money, stats, hunting = activities(activity, stats, health, monsters, money, hunting)
    if health < 1:
        print("You are dead...\n")
        break
print("\nThank you for playing my game!")