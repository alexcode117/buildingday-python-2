import os
from dotenv import load_dotenv
from beem import Hive
from beem.account import Account

# Cargar claves desde .env
load_dotenv()

ACTIVE_KEY = os.getenv("HIVE_ACTIVE_KEY")
USER = os.getenv("HIVE_USERNAME")

if not ACTIVE_KEY or not USER:
    raise RuntimeError("Faltan variables en .env")

# Conectar a Hive con la active key
h = Hive(keys=[ACTIVE_KEY])

# Crear objeto de la cuenta emisora
account = Account(USER, blockchain_instance=h)

# -------- CONFIGURA ESTOS VALORES --------
to = "mclarenf11"
amount = 1.000
asset = "HIVE"
memo = "Transferencia desde Python"
# -----------------------------------------

# Realizar la transferencia
tx = account.transfer(to, amount, asset=asset, memo=memo)

print("Transferencia enviada.")
print("TXID:", tx.get("trx_id", "No disponible"))
