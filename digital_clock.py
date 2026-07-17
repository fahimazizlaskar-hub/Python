# ==================================
# PROJECT 31 - DIGITAL CLOCK
# File Name: digital_clock.py
# Author: Fahim Aziz Laskar
# ==================================

from datetime import datetime
import time

print("=" * 40)
print("        DIGITAL CLOCK")
print("=" * 40)
print("Press Ctrl + C to Stop\n")

try:
    while True:
        current_time = datetime.now().strftime("%I:%M:%S %p")
        print("\rCurrent Time:", current_time, end="")
        time.sleep(1)

except KeyboardInterrupt:
    print("\n\nClock Stopped.")