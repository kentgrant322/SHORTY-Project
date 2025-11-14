import os
from dotenv import load_dotenv
import time
import random

# Load the .env file
load_dotenv()

class SecuritySystem:
    def __init__(self):
        self.system_name = os.getenv("SECURITY_SYSTEM_NAME", "UnknownSystem")
        self.alert_level = os.getenv("ALERT_LEVEL", "low")
        self.secret_key = os.getenv("DUMMY_SECRET_KEY", "none")

    def simulate_motion_sensor(self):
        """Simulates random motion detection."""
        return random.choice([True, False, False, False])

    def run(self):
        print(f"Starting Security System: {self.system_name}")
        print(f"Alert Level: {self.alert_level}")
        print(f"(Dummy) Secret Key Loaded: {self.secret_key}")
        print("System active...\n")

        while True:
            motion_detected = self.simulate_motion_sensor()

            if motion_detected:
                print("[ALERT] Motion detected! Triggering alarm...")
                print(f"System '{self.system_name}' responding at alert level '{self.alert_level}'.\n")
            else:
                print("No motion detected. Monitoring...")

            time.sleep(2)

if __name__ == "__main__":
    system = SecuritySystem()
    system.run()
