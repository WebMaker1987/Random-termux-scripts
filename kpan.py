import random
import time
import sys
import os
from colorama import Fore, Back, Style, init

# Initialize colorama
init(autoreset=True)

# Clear the terminal screen at the start for a fresh experience
def clear_screen():
    # Clear command for different OS
    if os.name == 'nt':  # For Windows
        os.system('cls')
    else:  # For macOS and Linux
        os.system('clear')

# List of colorful messages simulating panic
def random_color_message():
    messages = [
        f"{Fore.RED}{Back.BLACK} Kernel panic: CPU Exception {Style.BRIGHT}",
        f"{Fore.YELLOW}{Back.WHITE} SYSTEM CRITICAL ERROR {Style.BRIGHT}",
        f"{Fore.CYAN}{Back.RED} A fatal error occurred, system halted! {Style.BRIGHT}",
        f"{Fore.MAGENTA}{Back.GREEN} Panic Mode: Process Terminated {Style.BRIGHT}",
        f"{Fore.WHITE}{Back.YELLOW} Bootloop Detected! Rebooting... {Style.BRIGHT}"
    ]
    return random.choice(messages)

# Simulate a complex 'hacker' environment with random processes and failures
def simulate_kernel_panic():
    print(f"{Fore.GREEN}[INFO] Initializing fake kernel environment...")
    time.sleep(2)
    
    # Randomly simulate processes being executed over a longer duration
    for i in range(50):  # Increased number of processes (now 50)
        process = f"Process {i+1}"
        status = random.choice(["Running", "Failed", "Completed", "Suspended"])
        print(f"{Fore.YELLOW}[{process}] Status: {status}")
        time.sleep(random.uniform(1, 3))  # Variable delay between processes, now slower

    print(f"\n{Fore.RED}[ERROR] {random_color_message()}")
    time.sleep(2)

    # Simulate a fake "memory dump" with longer output
    print(f"\n{Fore.WHITE}[DEBUG] Memory dump:")
    for _ in range(100):  # Longer memory dump with 100 lines
        print(f"{random.choice([Fore.BLUE, Fore.GREEN, Fore.CYAN])}0x{random.randint(100000, 999999):X} : 0x{random.randint(0, 255):X}")
        time.sleep(random.uniform(0.2, 0.5))  # Slower dumps, now between 0.2 and 0.5 seconds

    # Simulate final crash or reboot
    print(f"\n{Fore.RED}{Back.BLACK} SYSTEM CRASHING... SYSTEM REBOOT IN PROGRESS... {Style.BRIGHT}")
    time.sleep(3)
    print(f"{Fore.WHITE}[INFO] Press any key to continue... (or system will reboot in 10 seconds)")

    # Simulate time countdown before crash
    for i in range(10, 0, -1):  # Countdown lasts for 10 seconds now
        print(f"{Fore.RED}[COUNTDOWN] Rebooting in {i} seconds...")
        time.sleep(1)

    print(f"\n{Fore.BLACK}{Back.RED} SYSTEM REBOOTING... {Style.BRIGHT}")
    sys.exit(1)

if __name__ == "__main__":
    try:
        # Clear the screen at the start to enhance the experience
        clear_screen()
        
        simulate_kernel_panic()
    except SystemExit as e:
        print(f"{Fore.RED}{Style.BRIGHT}[FATAL ERROR] {e}")
        sys.exit(1)

