from main import MENU, resources
from logo import coffee_machine
import time
import sys
from colorama import init, Fore, Style
import os

# Initialize colorama
init(autoreset=True)

on_off = input(Fore.YELLOW + "Type 'on' to turn on the machine or type 'off' to turn off the machine: ").lower()
print(Fore.CYAN + coffee_machine)
conti = True


def coins():
    quarters = int(input(Fore.BLUE + "How many quarters?: ")) * 0.25
    dimes = int(input(Fore.BLUE + "How many dimes?: ")) * 0.10
    nickles = int(input(Fore.BLUE + "How many nickles?: ")) * 0.05
    pennies = int(input(Fore.BLUE + "How many pennies?: ")) * 0.01
    total_cost = quarters + dimes + nickles + pennies
    return total_cost


def report():
    print(Fore.MAGENTA + "\n--- Machine Report ---")
    for item in resources:
        print(f"{item.capitalize()}: {resources[item]}")
    print("----------------------\n")


def coffee_sound(duration=5):
    """Simulate coffee machine sound."""
    for i in range(duration):
        sys.stdout.write(Fore.YELLOW + "\r☕ Brewing... " + "." * (i % 4))  # Animated dots
        sys.stdout.flush()
        time.sleep(1)
    print()  # New line after sound effect


def make_coffee(drink_name):
    emojis = {
        "espresso": "☕",
        "latte": "🥤",
        "cappuccino": "🍶☕"
    }
    brewing = {
        "espresso": 3,
        "latte": 6,
        "cappuccino": 9
    }
    for item in MENU[drink_name]["ingredients"]:
        if MENU[drink_name]["ingredients"][item] > resources[item]:
            print(Fore.RED + f"Sorry there is not enough {item}")
            return
    print(Fore.CYAN + "Please insert coins.")
    total = coins()
    cost = MENU[drink_name]["cost"]
    change = round(total - cost, 2)
    if total >= cost:
        for item in MENU[drink_name]["ingredients"]:
            resources[item] -= MENU[drink_name]["ingredients"][item]
        if total > cost:
            print(Fore.GREEN + f"Here is ${change} in change.")
        print(Fore.YELLOW + f"Making your {drink_name}...")

        # Play brewing sound + delay
        coffee_sound(brewing[drink_name])

        print(Fore.GREEN + f"Here is your {drink_name} {emojis[drink_name]} Enjoy!")
    else:
        print(Fore.RED + "Sorry, that's not enough money. Money refunded.")


if on_off == "on":
    print(Fore.GREEN + "Machine is now ON")
    while conti:
        coffee = input(
            Fore.CYAN + "What would you like? (espresso/latte/cappuccino) or 'report' to view resources, 'off' to stop: ").lower()
        if coffee == "latte":
            make_coffee("latte")
        elif coffee == "espresso":
            make_coffee("espresso")
        elif coffee == "cappuccino":
            make_coffee("cappuccino")
        elif coffee == "report":
            report()
        elif coffee == "off":
            print(Fore.RED + "Machine turned OFF.")
            conti = False
        else:
            print(Fore.YELLOW + "Kindly type from the given choices!")

elif on_off == "off":
    print(Fore.RED + "Machine is now OFF")
else:
    print(Fore.RED + "Invalid choice")
