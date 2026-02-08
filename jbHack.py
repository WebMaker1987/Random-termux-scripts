import time
import random
import sys
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

# Fake system commands (short & long)
commands = [
    "Rooting...",
    "Injecting...",
    "Exploiting...",
    "Decrypting...",
    "Bypassing...",
    "Unlocking...",
    "Accessing system core...",
    "Overwriting partitions...",
    "Injecting superuser privileges...",
    "Disabling security protocols...",
    "Executing deep system scan...",
    "Modifying kernel parameters...",
    "Scanning encrypted bootloader...",
]

# Infinite loop for fast scrolling effect
while True:
    command = random.choice(commands)
    
    # Print fake command in white
    sys.stdout.write(f"{Fore.WHITE}{command}\n")
    sys.stdout.flush()
    
    # Faster speed
    time.sleep(0.02)

