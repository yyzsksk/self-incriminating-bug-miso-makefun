import os

LINE = "Doorbell camera emailed my landlord a photo of Miso, the cat I've hidden from him for two years"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
