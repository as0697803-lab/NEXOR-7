
import datetime
import json
import os

class NEXOR7:
    def __init__(self):
        self.name = "NEXOR-7"
        self.version = "1.0"
        self.memory_file = "memory.json"
        self.memory = self.load_memory()

    def load_memory(self):
        if os.path.exists(self.memory_file):
            with open(self.memory_file, "r") as f:
                return json.load(f)
        return []

    def save_memory(self):
        with open(self.memory_file, "w") as f:
            json.dump(self.memory, f, indent=4)

    def talk(self, message):
        message = message.strip()

        if not message:
            return "Kuch bolo, main sun raha hoon."

        self.memory.append({
            "message": message,
            "time": str(datetime.datetime.now())
        })
        self.save_memory()

        if "hello" in message.lower() or "salam" in message.lower():
            return "Wa Alaikum Assalam! Main NEXOR-7 hoon."

        if "naam" in message.lower():
            return "Mera naam NEXOR-7 hai."

        return "Maine tumhari baat yaad rakh li. Aur batao!"

if __name__ == "__main__":
    ai = NEXOR7()
    print("NEXOR-7 ONLINE")
    print("Band karne ke liye exit likho.")

    while True:
        user = input("Tum: ")

        if user.lower() == "exit":
            break

        print("NEXOR-7:", ai.talk(user))
