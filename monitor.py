import psutil
import time
import sys

def display_stats():
    # Moves the cursor to the top-left to eliminate flickering
    sys.stdout.write("\033[H")
    
    print("=====================================")
    print("       MY FIRST SYSTEM MONITOR       ")
    print("=====================================")
    
    # Get CPU usage
    cpu = psutil.cpu_percent(interval=0.5)
    cpu_bar = int(cpu // 5)
    print(f"CPU Usage:    [{'|' * cpu_bar}{' ' * (20 - cpu_bar)}] {cpu}%     ")
    
    # Get RAM usage
    ram = psutil.virtual_memory()
    print(f"RAM Usage:    {ram.percent}% ({ram.used // (1024**2)}MB / {ram.total // (1024**2)}MB)    ")
    
    print("=====================================")
    print("  Press Ctrl+C to stop the monitor   ")
    sys.stdout.flush()

# Clear the screen once at the start
print("\033[2J")

try:
    while True:
        display_stats()
        time.sleep(0.5)
except KeyboardInterrupt:
    print("\nExiting tracker. Thanks for using!|FiveShards")
