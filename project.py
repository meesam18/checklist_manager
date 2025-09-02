
#Import JSON, sys, tabulate, os, rich, prompt_toolkit and time
import json
import sys
from tabulate import tabulate
import os
import time
from rich.console import  Console
from rich.panel import Panel
from rich.text import Text
from prompt_toolkit import prompt
from prompt_toolkit.styles import Style

#Displays the colourful information page and asks for name of the user

def show_info():
    console = Console()

    #Sets the colour of the text
    ORANGE = "#FFA500"

    #Displays the title
    title = Text("\nChecklist Manager", style = "bold magenta", justify = "center")

    #The information to be displayed
    description_text = """
    Welcome❤️  to Checklist Manager📝

    Here you can save the items you need for a destination. It could be something overseas🛫(like Paris:🗼) or something local(like The Beach: 🏖️ )

    This program does various functions using numbers. After you enter your name in the end, a table will pop up which will ask you to enter a number, which will take you to your desired function.

    The checklist is a combination of a destination and it's items. You can add ✅(or delete ❌) as many destinations and it's respective items as you want.
    You can also use the replace function to change an item in a particular destination(if misspelled)

    You can print out the entire checklist or items of a particular destination.

    After each function you will be asked if you want to repeat the function you just did, enter the Y, N or anything else, depending on what you desire.

    You can use numbers to select a destination/item(depending on the function) or can enter the exact word.

    Thats all for now. Have fun💓💓💓
    """

    #Sets the colour of the text to orange
    description = Text(description_text, style = ORANGE)

    #Fixes the box which will display the information
    panel = Panel(
        description,
        title = "Program Information",
        title_align = "left",
        border_style = "cyan",
        expand = False
    )

    #Prints out the title and box
    console.print(title)
    console.print(panel)

    #Makes sure whatever that the prompt asked from the user and their input is the same colour, i.e Orange
    style = Style.from_dict({
        'prompt' : f'{ORANGE} bold',
        '' : ORANGE
    })

    #Asks the user for their name
    name = prompt([('class:prompt', 'Please enter your name 😊\n')], style=style).strip().lower().capitalize()

    #Prints out the greeting
    console.print(f"\n[{ORANGE}]Hi {name} 💖[/]")

    #Waits for 2 seconds before prompting the user with the table
    time.sleep(2)

show_info()
#Displays the various functions the program can do and asks the user to choose a particular function
def main():

    #Displays info and prompts the user for their name

    #Displays the table and keeps on asking the user to input the required function
    while True:
        table = [["1","To add a new destination and items"],
        ["2","To delete a destination with its items"],
        ["3","To add items to an already present destination"],
        ["4", "To remove items from a destination"],
        ["5", "To replace an item in a particular destination"],
        ["6", "To check items of a particular destination"],
        ["7", "To print out your list"],["8", "To stop the prompt"]]
        print(tabulate(table, headers=["Option", "Function"], tablefmt="fancy_grid"))

        try:
            #Asks the user to input an integer
            number = int(input("Enter a number for the function you want to do: "))
            check_number(number)
        except ValueError:
            #If its not an int displays an error
            print("\nInvalid input. Please enter a number\n")

#Capitalizes all the input
def all_input(prompt):

    #Strips all whitespaces, lowers the string and then capitalizes it
    return input(prompt).strip().lower().capitalize()

#Loads and opens the file
def load(file_name  ="user_list.json"):
    try:
        with open(file_name, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):

        return{}


#Saves the changes in the file
def save(data, file_name  ="user_list.json"):
    with open(file_name, "w") as file:
        json.dump(data, file, indent=2)


#Asks the user if they would like to do the same function again
def repeat(func, *args, **kwargs):
    answer = all_input("\nDo you want to repeat the same function you did right now?\nPlease type 'Y' for yes, 'N' to go back to the main menu and anything else to exit the program: ")
    while True:
        if answer == "Y":
            #Repeats the function
            func(*args, **kwargs)
        elif answer == "N":
            #Goes to main and prompts the table
            time.sleep(1)
            main()
        else:
            #Exits the program
            check_number(8)


#Checks how many destinations are already present in the file and does soemthing accordingly
def check_destinations(file_name = "users_list.json"):
    with open(file_name, "r") as file:
        dlist = json.load(file)

    destinations = list(dlist.keys())

    l = len(destinations)

    if l == 0:
        #Informs the user that the checklist is empty and goes to main so the user can add a destination
        print("Your checklist is currently empty. Please press 1 to add a destination.")
        time.sleep(1)
        main()

    elif l == 1:
        #Immediately returns the only present destination
        return destinations[0]

    else:
        #Prints out the destinations present
        print("\nDestinations present:")
        for i, _ in enumerate(destinations, 1):
            print(f"{i}. {_}")

        #Asks the user to select a destination to carry out the required fucntion and puts it through all_input
        dest = all_input("Please select the destination: ")
        return dest


#Checks what number the user inputted and carries out a function accordingly
def check_number(n):
        if n == 1:
            checklist = get_checklist()

        if n == 2:
            delete_checklist()

        if n == 3:
            add_items()

        if n == 4:
             delete_items()

        if n == 5:
            replace_item()

        if n == 6:
            print_specific_destination()

        if n == 7:
            print_checklist()

        if n == 8:
            sys.exit("\nProgram stopped!!\nIf you want to restart the program, please type 'python project.py'")


#Gets the destination and its items from the user
def get_checklist(file_name = "users_list.json"):
    while True:
        destination = all_input("Please type the destination you want to add: ")

        both = {}
        items = []

        print("Type 'stop' after you have added the items, to stop adding more items 🙂")

        while True:
            item = all_input(f"Item: ")
            if item == "Stop":
                break
            items.append(item)

        both[destination] = items

        if not os.path.exists(file_name):
            save(both, file_name)

        else:
            with open(file_name, "r") as file:
                try:
                    dlist = json.load(file)
                except json.JSONDecodeError:
                    dlist = {}

            dlist[destination] = items

            save(dlist, file_name)
            print(f"{destination} and {items} added")

        time.sleep(1)

        repeat(get_checklist, file_name)


#Deletes a particular destination from the checklist using the user's input
def delete_checklist(file_name = "users_list.json"):
    try:
        destinations = load(file_name)
        only_dest = list(destinations.keys())
        dest = check_destinations()

        if dest.isdigit():
            index = int(dest)
            if 0 < index < len(destinations)+1:
                del destinations[only_dest[index-1]]
                print(f"{only_dest[index-1]} deleted")
            else:
                raise IndexError

        elif dest in destinations:
            del destinations[dest]
            print(f"{dest} deleted")

        else:
            raise TypeError

        save(destinations, file_name)

        repeat(delete_checklist, file_name)

        time.sleep(1)

    except IndexError:
        print(f"Invalid index \"{index}\". Please try again🙁")
        time.sleep(1)
        delete_checklist()

    except TypeError:
        print(f"Destination \"{dest}\" not present. Please try again🙁")
        time.sleep(1)


#Adds more items to an already present destination
def add_items(file_name = "users_list.json"):
    try:
        destinations = load(file_name)
        only_dest = list(destinations.keys())
        dest = check_destinations()

        if dest.isdigit():
            index = int(dest)
            if 0 < index < len(destinations)+1:
                dest = only_dest[index-1]

            else:
                raise IndexError

        elif dest in destinations:
            pass

        else:
            raise KeyError

        new_items = []
        items = destinations[dest]
        print(f"Items in {dest}: ")
        for ind, c_items in enumerate(items, 1):
            print(f"{ind}. {c_items}")

        print("Type 'stop' after you have added the items, to stop adding more items 🙂")
        while True:
            item = all_input("Item: ")
            if item == "Stop":
                break
            items.append(item)
            new_items.append(item)

        print(f"{', '.join(new_items)} added to {dest}")

        save(destinations, file_name)

        time.sleep(1)
        repeat(add_items, file_name)

    except KeyError:
        print(f"Destination \"{dest}\" not present. Please try again🙁")
        time.sleep(1)
        add_items()

    except IndexError:
        print(f"Invalid index \"{index}\". Please try again🙁")
        time.sleep(1)
        add_items()


#Deletes items already present from a destination
def delete_items(file_name = "users_list.json"):
    try:
        destinations = load(file_name)
        only_dest = list(destinations.keys())
        dest = check_destinations()


        if dest.isdigit():
            index = int(dest)
            if 0 < index < len(destinations)+1:
                dest = only_dest[index-1]

            else:
                raise IndexError

        elif dest in destinations:
            pass

        else:
            raise KeyError

        items = destinations[dest]
        print(f"Items in \"{dest}\": ")
        for ind, c_items in enumerate(items, 1):
            print(f"{ind}. {c_items}")

        n_items = []
        to_delete = []
        removed = []

        print("Type 'stop' after you have removed the items, to stop removing more items 🙂")

        while True:
            item = all_input("Item: ")
            if item == "Stop":
                break
            else:
                if item.isdigit():
                    i = int(item)
                    if 0<i<len(items)+1:
                        current_item = items[i-1]
                    else:
                        raise IndexError
                else:
                    current_item = item

                to_delete.append(current_item)

        for i in to_delete:
            if i in destinations[dest]:
                while i in destinations[dest]:
                    destinations[dest].remove(i)
                    removed.append(i)

            else:
                n_items.append(i)

        if removed:
            print(f"\nRemoved from \"{dest}\": {', '.join(removed)}")

        if n_items:
            print(f"\nNot present in \"{dest}\": {', '.join(n_items)}")

        save(destinations, file_name)

        time.sleep(1)
        repeat(delete_items, file_name)

    except KeyError:
        print(f"Destination \"{dest}\" not present. Please try again🙁")
        time.sleep(1)
        delete_items()

    except IndexError:
        print(f"Invalid index \"{index}\". Please try again🙁")
        time.sleep(1)
        delete_items()


#Replaces an item with another item. Usually incase of typos
def replace_item(file_name = "users_list.json"):
    try:
        destinations = load(file_name)
        only_dest = list(destinations.keys())
        dest = check_destinations()


        if dest.isdigit():
            index = int(dest)
            if 0 < index < len(destinations)+1:
                dest = only_dest[index-1]

            else:
                raise IndexError

        elif dest in destinations:
            pass

        else:
            raise KeyError


        items = destinations[dest]
        print(f"\nItems in {dest}: ")
        for ind, c_items in enumerate(items, 1):
            print(f"{ind}. {c_items}")

        item = all_input("\nPlease type the item you want to replace: ")
        if item.isdigit():
            i = int(item)
            if 0<i<len(items)+1:
                item = items[i-1]
            else:
                raise IndexError
        else:
            pass

        if item in items:
            replacement = all_input(f"Please type the item you want to replace \"{item}\" with: ")
            index = items.index(item)
            items[index] = replacement
            print(f"\n\"{item}\" replaced with \"{replacement}\"")

        else:
            raise TypeError

        save(destinations, file_name)

        time.sleep(1)
        repeat(replace_item, file_name)

    except KeyError:
        print(f"Destination \"{dest}\" not present.\nPlease press 1 to enter new destination")
        time.sleep(1)

    except IndexError:
        print(f"Invalid index \"{dest}\". Please try again🙁")
        time.sleep(1)
        replace_item()

    except TypeError:
        print(f"Item \"{item}\" not present in {dest}. Please try again🙁")
        time.sleep(1)
        replace_item()


#Prints out a specific destination that the user wants from the checklist
def print_specific_destination(file_name = "users_list.json"):
    try:
        destinations = load(file_name)
        only_dest = list(destinations.keys())
        dest = check_destinations()

        if dest.isdigit():
            index = int(dest)
            if 0 < index < len(destinations)+1:
                print(f"\nItems in {only_dest[index-1]}: ")
                current_dest = destinations[only_dest[index-1]]
                for ind, c_items in enumerate(current_dest, 1):
                    print(f"{ind}. {c_items}")

            else:
                raise IndexError

        elif dest in destinations:
            print(f"\nItems in {dest}: ")
            for ind, c_items in enumerate(destinations[dest], 1):
                print(f"{ind}. {c_items}")

        else:
            raise TypeError


        time.sleep(1)
        repeat(print_specific_destination, file_name)

    except TypeError:
        print(f"Destination \"{dest}\" not present. Please try again🙁")
        time.sleep(1)
        print_specific_destination()

    except IndexError:
        print(f"Invalid index \"{dest}\". Please try again🙁")
        time.sleep(1)
        print_specific_destination()


#Prints out the entire checklist
def print_checklist(file_name = "users_list.json"):
    with open(file_name, "r") as file:
        load = json.load(file)
        if not load:
            print("Your checklist is currently empty. Please add a destination first.")
            time.sleep(1)
            return
        print()
        print("\n".join("{} : {}".format(k, v) for k, v in load.items()))

    time.sleep(2)


if __name__ == "__main__":
    main()
