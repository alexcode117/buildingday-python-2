import os
from dotenv import load_dotenv
from beem import Hive

# Cargar variables de entorno
load_dotenv()

# Leer datos desde .env
voter = "alexcode117"
author = "testdevshive"
permlink = "dos-perros-por-un-dolar-20251122t193411z"
weight = 10000.0  # 100% por defecto
posting_key = os.getenv("HIVE_POSTING_KEY")

# Inicializar Hive con la active/posting key
hive = Hive(keys=[posting_key])

indentifier=f"@{author}/{permlink}"

# Realizar voto
tx = hive.vote(account=voter, weight=weight, identifier=indentifier)

# Mostrar resultado
print("✅ Voto realizado con éxito")
print("TXID:", tx["trx_id"])
