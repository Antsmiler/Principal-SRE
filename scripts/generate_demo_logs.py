import random
import time
import sys
from datetime import datetime

ERRORS = [
    "ERROR: Connection refused",
    "ERROR: Timeout occurred",
    "ERROR: Invalid credentials",
    "WARN: Disk space low",
    "INFO: User login successful",
]

def generate_logs(outfile, rate=10, spike_every=30):
    count = 0
    while True:
        now = datetime.now().isoformat()
        msg = random.choice(ERRORS)
        if count % spike_every == 0:
            msg = "ERROR: Spike detected!"
        line = f"{now} {msg}\n"
        outfile.write(line)
        outfile.flush()
        time.sleep(1.0 / rate)
        count += 1

if __name__ == "__main__":
    with open(sys.argv[1], "a") as f:
        generate_logs(f)