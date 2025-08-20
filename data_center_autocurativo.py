import random
import time

class DataCenter:
    def __init__(self):
        self.disk_temp = random.randint(60, 80)
        self.io_latency = random.randint(100, 250)
        self.actions = []

    def monitor(self):
        self.disk_temp += random.randint(-3, 3)
        self.io_latency += random.randint(-20, 20)

    def analyze(self):
        self.actions.clear()
        if self.disk_temp > 75:
            self.actions.append("migrate workload from overheated disk")
        if self.io_latency > 200:
            self.actions.append("isolate node for diagnostics")

    def act(self):
        for action in self.actions:
            print(f"Executing action: {action}")

def main():
    dc = DataCenter()
    for _ in range(5):
        dc.monitor()
        print(f"Disk temp: {dc.disk_temp}°C, IO latency: {dc.io_latency}ms")
        dc.analyze()
        if dc.actions:
            dc.act()
        else:
            print("No actions needed.")
        time.sleep(2)

if __name__ == "__main__":
    main()
