# CHECKLIST MANAGER
#### Video Demo:  <URL HERE>
#### Description:
This is a checklist manager program that lets you save destinations (local or overseas) and items that you would like to carry/need for that destination. It's built using python in VSCode and its a terminal based program. It uses a colourful interface, with simple and concise instructions with clear menu and error messages that makes it very user-friendly

## The program allows the user to do various functions:
- **Creating unlimited destination with its items**
- **Deleting destinations**
- **Adding items to a particular destination**
- **Deleting items from a particular destination**
- **Replacing an item(Incase of a typo)**
- **Printing out the items of a particular destination**
- **Printing out the entire checklist**

## The program also does a lot for a user-friendly interface
- **An information page that explains the programs and gives instructions at the start of the program**
- **Asks the name of the user to give it a personal touch**
- **Displays an error message if the user made a mistake and gives clear instructions for the user to handle the error**
- **A table with all the functions that the user can do**
- **All the destinations and items are indexed which helps the user to select using their index rather than typing out the name(solves typos and makes it easier to use)**
- **Uses JSON to save the checklist for persistence**
- **A repeat function at the end of every function with clear instructions that allows the user to repeat the function they just did(eg: Adding a second destination and items after adding 1 destination and items)**
- **If the user exits the program, clear instructions are given as to how to start the program again**
- **Even if the user closes the VSCode, the file remembers what they saved and they can easily print out the destinations and items that they saved in the file**

<ins>The purpose of this program is to create a checklist that a user can refer to before going to a particular place once in a while or on a daily basis</ins>

## How to run:
```bash
git clone https://github.com/meesam18/project.git
cd project
```

## Install dependencies:
```bash
pip install -r requirements.txt
```

## Run the program:
```bash
python project.py
```

## Requirements:
Python 3.8+
tabulate
rich
prompt_toolkit


## Example usage:
...
Welcome❤️  to Checklist Manager📝
...
Please enter your name 😊
> Name

Hi Name 💖

                        MAIN MENU
╒══════════╤════════════════════════════════════════════════╕
│   Option │ Function                                       │
╞══════════╪════════════════════════════════════════════════╡
│        1 │ To add a new destination and items             │
├──────────┼────────────────────────────────────────────────┤
│        2 │ To delete a destination with its items         │
├──────────┼────────────────────────────────────────────────┤
│        3 │ To add items to an already present destination │
├──────────┼────────────────────────────────────────────────┤
│        4 │ To remove items from a destination             │
├──────────┼────────────────────────────────────────────────┤
│        5 │ To replace an item in a particular destination │
├──────────┼────────────────────────────────────────────────┤
│        6 │ To check items of a particular destination     │
├──────────┼────────────────────────────────────────────────┤
│        7 │ To print out your list                         │
├──────────┼────────────────────────────────────────────────┤
│        8 │ To stop the prompt                             │
╘══════════╧════════════════════════════════════════════════╛
Enter a number for the function you want to do: 1
Please type the destination you want to add: Library
Type 'stop' after you have added the items, to stop adding more items 🙂
Item: Book
Item: Pen
Item: Laptop
Item: Bottle
Item: Stop
Library and ['Book', 'Pen', 'Laptop', 'Bottle'] added

Do you want to repeat the same function you did right now?
Please type 'Y' for yes, 'N' to go back to the main menu and anything else to exit the program:

To add another destination and items type Y
To go back to the main menu type N
To stop the program type anything other than Y and N

## Author:
Created by Meesam Panjwani
