import psutil
import time
import platform
import subprocess
import sys

# --- CONFIGURATION & ART ---
RED = "\033[91m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
BLUE = "\033[94m"
RESET = "\033[0m"

# The logo is stored as a raw string outside the loop
LOGO_ART = r"""             `ooo//:
            `+o//o:
            `+oo//oo:
            - +oo//oo+:
          `/: -:+//ooo+:
         `/+++++//+++++:
        `/++++++//++++++:
       `/+++oooo//oooooooo/`
      ./ooosssso//osssssso+`
     .oossssso-`//`/osssss+`
    -osssssso.  //  :ssssssso.
   :osssssss/  //  osssso+++.
  /ossssssss/  //  +sssoooo/-
 `/osssso+/: -  //  -:/+osssso+-
 `+sso+:-        //      `.-/+oso:
  ++:            //         `-/+/
                 /             /"""

def get_sys_info():
    kernel = platform.release()
    try:
        # Using simple shell calls to get system specs
        cpu_name = subprocess.check_output("grep 'model name' /proc/cpuinfo | head -1 | cut -d: -f2", shell=True).decode().strip()
        gpu_name = subprocess.check_output(r"lspci | grep -i 'vga\|3d\|display'", shell=True).decode().strip().split(': ')[-1]
    except:
        cpu_name, gpu_name = "Unknown CPU", "Unknown GPU"
    return cpu_name, gpu_name, kernel

def display_stats():
    # 1. Fetch current data
    cpu_name, gpu_name, kernel = get_sys_info()
    cpu = psutil.cpu_percent(interval=None)
    ram = psutil.virtual_memory()

    # 2. Determine colors
    cpu_col = RED if cpu > 80 else (YELLOW if cpu > 50 else GREEN)
    ram_col = RED if ram.percent > 80 else (YELLOW if ram.percent > 50 else GREEN)

    # 3. Construct the entire frame as one string to prevent flickering/duplication
    frame = "\033[H\033[J"  # Move to home and clear screen
    frame += f"{RED}{LOGO_ART}{RESET}\n"
    frame += f"{BLUE}--- System Information ----------------{RESET}\n"
    frame += f" Kernel: {kernel}\n"
    frame += f" CPU:    {cpu_name}\n"
    frame += f" GPU:    {gpu_name}\n"
    frame += f"{BLUE}--- Live Usage ------------------------{RESET}\n"
    frame += f"CPU: {cpu_col}{cpu:>5}%{RESET} | {cpu_col}{'█' * int(cpu // 5)}{RESET}\n"
    frame += f"RAM: {ram.percent:>5}%{RESET} | {ram_col}{'█' * int(ram.percent // 5)}{RESET}\n"
    frame += f"{BLUE}---------------------------------------{RESET}\n"
    frame += "Press Ctrl+C to exit."

    # 4. Write to stdout
    sys.stdout.write(frame)
    sys.stdout.flush()

# --- INITIALIZATION ---
# Clear screen once at the very start
sys.stdout.write("\033[2J")

try:
    while True:
        display_stats()
        time.sleep(1)
except KeyboardInterrupt:
    print(f"\n{RED}Exiting...|FiveShards|{RESET}")
