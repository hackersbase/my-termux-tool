import os
import sys

def main():
    print("====================================")
    print("     WELCOME TO MY TERMUX TOOL      ")
    print("====================================")
    print("[1] System Update Karein")
    print("[2] My IP Address Dekhein")
    print("[3] Exit")
    print("====================================")
    
    choice = input("Option select karein (1-3): ")
    
    if choice == '1':
        print("\nSystem update ho raha hai...\n")
        os.system("pkg update && pkg upgrade -y")
    elif choice == '2':
        print("\nAapki IP details:\n")
        os.system("curl ifconfig.me")
        print("\n")
    elif choice == '3':
        print("\nBye Bye!")
        sys.exit()
    else:
        print("\nGalat option!")
        main()

if __name__ == "__main__":
    main()


