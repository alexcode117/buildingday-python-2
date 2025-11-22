from dotenv import load_dotenv
from beem import Hive
import os

load_dotenv()

posting_key = os.getenv("HIVE_POSTING_KEY")
author = os.getenv("HIVE_USERNAME")

h = Hive(keys=[posting_key])

title = "Dos perros por un dolar"
body = "Son perros pero calientes"

payload = h.post(
    title=title,
    body=body,
    author=author,
    tags=["python", "hive"]
)

print("¡Post publicado!")
print("URL:")
print(f"https://peakd.com/@{author}")
print("Permlink:")
print(payload)