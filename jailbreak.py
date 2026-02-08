import time
import random
import sys
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# Fake system commands
commands = [
    "Bypassing root permissions...",
    "Injecting custom kernel modules...",
    "Exploiting memory allocation vulnerabilities...",
    "Decrypting secure boot...",
    "Injecting payload into system...",
    "Downloading root access script...",
    "Overwriting system partitions...",
    "Disabling security patches...",
    "Accessing secure bootloader...",
    "Granting superuser privileges...",
    "Bypassing firewall protection...",
    "Installing exploit package...",
    "Executing privileged commands...",
]

# Fake progress indicators
progress_bars = ["[▓▓▓▓▓-----]", "[▓▓▓▓▓▓▓▓--]", "[▓▓▓▓▓▓▓▓▓▓]"]

# Infinite loop to display the effect
while True:
    command = random.choice(commands)
    progress = random.choice(progress_bars)
    
    # Random colors for hacking effect
    color = random.choice([Fore.GREEN, Fore.CYAN, Fore.YELLOW, Fore.RED])
    
    # Print fake command with effect
    sys.stdout.write(f"{color}{command} {progress}\n")
    sys.stdout.flush()
    
    # Speed of scrolling effect
    time.sleep(0.05)

