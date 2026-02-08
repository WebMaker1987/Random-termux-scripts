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
    time.sleep(1)
    
    # Randomly simulate processes being executed over a longer duration
    for i in range(10):  # Increased number of processes
        process = f"Process {i+1}"
        status = random.choice(["Running", "Failed", "Completed", "Suspended"])
        print(f"{Fore.YELLOW}[{process}] Status: {status}")
        time.sleep(random.uniform(0.5, 1.5))  # Variable delay between processes

    print(f"\n{Fore.RED}[ERROR] {random_color_message()}")
    time.sleep(1)

    # Simulate a fake "memory dump" with longer output
    print(f"\n{Fore.WHITE}[DEBUG] Memory dump:")
    for _ in range(20):  # Longer memory dump
        print(f"{random.choice([Fore.BLUE, Fore.GREEN, Fore.CYAN])}0x{random.randint(100000, 999999):X} : 0x{random.randint(0, 255):X}")
        time.sleep(random.uniform(0.1, 0.3))

    # Simulate final crash or reboot
    print(f"\n{Fore.RED}{Back.BLACK} SYSTEM CRASHING... SYSTEM REBOOT IN PROGRESS... {Style.BRIGHT}")
    time.sleep(2)
    print(f"{Fore.WHITE}[INFO] Press any key to continue... (or system will reboot in 5 seconds)")

    # Simulate time countdown before crash
    for i in range(5, 0, -1):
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

