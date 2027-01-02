#-_-
c = "\033[35m"
f = "\033[0m"
baner = r"""
 ____  _____ _     ___ ____
|  _ \| ____| |   |_ _/ ___|
| |_) |  _| | |    | | |
|  _ <| |___| |___ | | |___
|_| \_\_____|_____|___\____|
"""


import os


def clear():
    os.system("cls" if os.name == "nt" else "clear")
    
    
from tools import heimdall, lucy


def main():
    while True:
        print(c + baner + f)
        print("0. Exit")
        print("1. Heimdall")
        print("2. Lucy")
        option = input("")
    
        if option == "0":
            break 

        elif option == "1":
            try :
                print("password generator")
                length = int(input("choose the lenght: "))
                print("password: ", heimdall.generate(length))
            except ValueError:
                print("try with a valid number") 
                
        elif option == "2":
            print("comming soon")
        else :
            print("error")


if __name__ == "__main__":
    main()

