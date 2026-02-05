import time

class Omnitrix:
    def __init__(self):
        self.aliens = []
        self.index = 0          # Current selected alien
        self.state = "IDLE"     # IDLE, ACTIVE, COOLDOWN
        self.energy = 100       # Omnitrix energy %
        self.locked = False     # DNA lock

    # Show current status
    def status(self):
        print("\n--- OMNITRIX STATUS ---")
        print("Selected Alien:", self.aliens[self.index])
        print("State:", self.state)
        print("Energy:", self.energy, "%")
        print("Locked:", self.locked)
        print("----------------------\n")

    # Scroll through aliens
    def scroll(self):
        if self.state != "IDLE":
            print("⚠ Cannot scroll now.")
            return
        self.index = (self.index + 1) % len(self.aliens)
        print("🔄 Dial:", self.aliens[self.index])

    # Activate / transform
    def activate(self):
        if self.locked:
            print("🔒 DNA LOCK! Recalibration needed.")
            return
        if self.state != "IDLE":
            print("⚠ Omnitrix busy.")
            return
        if self.energy < 20:
            print("🔋 Low energy! Cannot transform.")
            return

        alien = self.aliens[self.index]
        self.state = "ACTIVE"
        self.energy -= 20
        print(f"🟢 TRANSFORMING → {alien}")
        time.sleep(5)  # transformation duration
        self.deactivate()

    # Auto-revert
    def deactivate(self):
        print("🔴 Reverting to human form...")
        self.state = "COOLDOWN"
        time.sleep(2)  # cooldown duration
        self.state = "IDLE"

    # DNA error / lock
    def dna_error(self):
        print("❌ DNA mismatch detected!")
        self.locked = True

    # Recharge energy
    def recharge(self):
        self.energy = min(100, self.energy + 30)
        print("🔋 Energy recharged!")
