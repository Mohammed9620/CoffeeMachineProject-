from data import MENU,resources
money=0
main_flag=True


def user_report():
    print(f"water: {resources['water']}ml \nmilk: {resources['milk']}ml \ncoffee: "
          f"{resources['coffee']}g\nmoney:${money}")


def user_espresso():
    global money
    money_for_espresso = 0
    money_flag = True
    if resources['water'] >= MENU['espresso']['ingredients']['water']  and resources['coffee'] >= MENU['espresso']['ingredients']['coffee']:
        money_for_espresso = float(input(f"Please Enter Money....the latte will be cost ${MENU['espresso']['cost']} to continue the order : "))
        while money_flag:
            if money_for_espresso ==MENU['espresso']['cost']:
                money += MENU['espresso']['cost']
                print("payment successful..Here is your espresso sir")
                resources['water'] -= MENU['espresso']['ingredients']['water']
                resources['coffee'] -= MENU['espresso']['ingredients']['coffee']
                money_flag = False
            elif money_for_espresso > MENU['espresso']['cost']:
                money+=MENU['espresso']['cost']
                money_for_espresso -= MENU['espresso']['cost']
                print(f"Here is {money_for_espresso} in change")
                print("payment successful..Here is your espresso sir")
                money_flag = False
            elif money_for_espresso < MENU['espresso']['cost']:
                money_for_espresso += float(input(f"Please Enter {MENU['espresso']['cost'] - money_for_espresso} to continue the order"))

    else:
        print("Sorry there is not enough ingredients")


def user_latte():
    global money
    money_for_latte=0
    money_flag=True
    if resources['water']>=MENU['latte']['ingredients']['water']and resources['milk']>=MENU['latte']['ingredients']['milk'] and resources['coffee']>=MENU['latte']['ingredients']['coffee']:
        money_for_latte=float(input(f"Please Enter Money....the latte will be cost $:{MENU['latte']['cost']} to continue the order "))
        while money_flag:
            if money_for_latte == MENU['latte']['cost']:
                money += MENU['latte']['cost']
                print("payment successful..Here is your latte sir")
                resources['water'] -= MENU['latte']['ingredients']['water']
                resources['milk'] -= MENU['latte']['ingredients']['milk']
                resources['coffee'] -= MENU['latte']['ingredients']['coffee']
                money_flag = False
            elif money_for_latte > MENU['latte']['cost']:
                money += MENU['latte']['cost']
                money_for_latte -= MENU['latte']['cost']
                print(f"Here is {money_for_latte} in change")
                print("payment successful..Here is your latte sir")
                money_flag = False
            elif money_for_latte < MENU['latte']['cost']:
                money_for_latte+=float(input(f"Please Enter {MENU['latte']['cost']- money_for_latte} to continue the order"))

    else:
        print("Sorry there is not enough ingredients")


def user_cappuccino():
    global money
    money_for_cappuccino = 0
    money_flag = True
    if resources['water'] >= MENU['cappuccino']['ingredients']['water'] and resources['coffee'] >= MENU['cappuccino']['ingredients']['coffee']and resources['milk']>=MENU['cappuccino']['ingredients']['milk']:
        money_for_cappuccino = float(input(f"Please Enter Money....the latte will be cost $:{MENU['cappuccino']['cost']} to continue the order "))
        while money_flag:
            if money_for_cappuccino == MENU['cappuccino']['cost']:
                money += MENU['cappuccino']['cost']
                print("payment successful..Here is your cappuccino sir")
                resources['water'] -= MENU['cappuccino']['ingredients']['water']
                resources['coffee'] -= MENU['cappuccino']['ingredients']['coffee']
                resources['milk']  -=MENU['cappuccino']['ingredients']['milk']
                money_flag = False
            elif money_for_cappuccino > MENU['cappuccino']['cost']:
                money += MENU['cappuccino']['cost']
                money_for_cappuccino -= MENU['cappuccino']['cost']
                print(f"Here is {money_for_cappuccino} in change")
                print("payment successful..Here is your cappuccino sir")
                money_flag = False
            elif money_for_cappuccino < MENU['cappuccino']['cost']:
                money_for_cappuccino += float(input(f"Please Enter {MENU['cappuccino']['cost'] - money_for_cappuccino} to continue the order"))

    else:
        print("Sorry there is not enough ingredients")##


def refill():
    refill_choice=input("What would you like to refill?(water/milk/coffee)")
    how_much=int(input(f"How much would you like to refill {refill_choice} ?"))
    if refill_choice=="water":
        resources['water']+=how_much
        print(resources['water'])
        print("You have successfully refilled")
    elif refill_choice=="milk":
        resources['milk']+=how_much
        print("You have successfully refilled")
    elif refill_choice=="coffee":
        resources['coffee']+=how_much
        print("You have successfully refilled")


while main_flag :
    user_want=input("What would you like? (espresso/latte/cappuccino):").lower()
    if user_want=="report":
        user_report()
    elif user_want=="latte":
        user_latte()
    elif user_want=="espresso":
        user_espresso()
    elif user_want=="cappuccino":
        user_cappuccino()
    elif user_want=="refill":
        refill()
    if user_want=="off":
        main_flag=False
        print("Have a good day")