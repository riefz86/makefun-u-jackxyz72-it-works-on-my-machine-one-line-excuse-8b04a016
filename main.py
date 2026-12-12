import os

ENTRY = "It works on my machine, which is unfair to production: my laptop is also the database, the cron job, and a sticky note reading DO NOT RESTART since March."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
