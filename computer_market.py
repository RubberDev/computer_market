import sys
import time
import webbrowser



num1 = "Windows Phone"
num2 = "Framework 9000"
num3 = "ProDesk 600"
num4 = "Vista eMachine"
num5 = "HP Pavilion (Refurbished)"
num6 = None
selected_Device = num6



lodge_complaint = "https://media.tenor.com/Ld5hJQdGT9EAAAAe/damn-bird.png"
refund_policy = "https://media.tenor.com/Gn1pcDsc-3UAAAAM/fartsoundeffect.gif"

print("Super Awesome Computer Market!\nAwesome Store Copylight 2026\nNo Rights Allowed :)\n")
print("Opening shop interface...\n")

br = "\n"
br2 = "\n\n"




### LISTING DICT (Unused) ###
cur_Listing = {
    "HB ProDesk 1234 SFF" : 150,
    "Bell OptiPlex 000" : 200
}


### MAIN MENU ###
def MainMenu(Header = "\nMain Menu"):
    print(f"{Header}{br2}")
    
    print("1 - Browse current listings")
    print("2 - Lodge complaint")
    print("3 - View refund policy")
    print("4 - View terms of use")
    print("5 - Exit Application")
    while True:
        try:
            choose_Option = int(input("Choose an option: "))
            
            break
        except ValueError:
            print("Error: You should only type a single number corresponding with each option!")
            MainMenu()
    
    if choose_Option == 1:
        ShopMenu()
    elif choose_Option == 2:
        OpenTab(url = lodge_complaint)
    elif choose_Option == 3:
        OpenTab(url = refund_policy)
    elif choose_Option == 4:
        Terms()
    elif choose_Option == 5:
        QuitApp()
 

### EXIT ###
def QuitApp():
    print("Are you sure you would like to close the application?")
    Quit = input("Y or N\n")
    if Quit.capitalize() == "Y":
        sys.exit(0)
    else:
        MainMenu()


### ToS ###
def Terms():
    print("By using this application you agree that your soul and internal organs are from here on property of the Awesome Store.\n")
    print("You forfeit your right to file a legal motion in any court of law within the United States and it's territories.\n")
    print("You agree that this company is not in any way responsible for financial outcomes brought upon the user by using this application.\n")
    
    
    Return = input("Press enter to return to the main menu")
    
    MainMenu()
    

### FUNNY ###
def OpenTab(url : str):
    webbrowser.open_new_tab(url)
    MainMenu()




### SHOP MENU ###
def ShopMenu(Header = "\nCurrent Listings"):
    wordtofind = "N/A"
    print(f"{Header}{br2}")
    
    
    

    
    print("1 - The Windows Phone - $100,000\n")
    print("2 - Framework 9000 - $750\n")
    print("3 - HP ProDesk 600 G1 SFF - $220\n")
    print("4 - Windows Vista eMachine - $100\n")
    print("5 - HP Pavilion (Refurbished) - $75\n")
    print(f"{br}")
    print("6 - Deselect Item")
    print("7 - Checkout")
    print("8 - Return to Main Menu")
    
    while True:
        try:
            choose_Option = int(input("Choose an option: "))
            
            break
        except ValueError:
            print("Error: You should only type a single number corresponding with each option!")
            ShopMenu()
    
    if choose_Option == 1:
        device_selected = num1
        print(f"Selected device: {device_selected}")
        ShopMenu()
    elif choose_Option == 2:
        device_selected = num2
        print(f"Selected device: {device_selected}")
        ShopMenu()
    elif choose_Option == 3:
        device_selected = num3
        print(f"Selected device: {device_selected}")
        ShopMenu()
    elif choose_Option == 4:
        device_selected = num4
        print(f"Selected device: {device_selected}")
        ShopMenu()
    elif choose_Option == 5:
        device_selected = num5
        print(f"Selected device: {device_selected}")
        ShopMenu()
    elif choose_Option == 6:
        device_selected = num6
        print(f"Selected device: {device_selected}")
        ShopMenu()
    
    # This part is broken
    if choose_Option == 7:
        device_selected
        if device_selected == num6:
            print("You have not selected an item!")
            ShopMenu()
        else:
            print("Your order has been placed!\nDon't worry, we already have your location and payment info for your convenience :3")
            ShopMenu()
    elif choose_Option == 8:
        MainMenu()
    
    
    

### MAIN FUNC ###
def Application():
   MainMenu()
   #ShopMenu()
    

Application()