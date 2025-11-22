import json, os
from dotenv import load_dotenv
from beem import Hive

# Cargar variables de entorno
load_dotenv()

posting_key = os.getenv("HIVE_POSTING_KEY")
username = os.getenv("HIVE_USERNAME")

# Inicializar Hive con la active/posting key
hive = Hive(keys=[posting_key])

# ID que identifica la aplicación/protocolo. Máximo 32 caracteres.
# Las aplicaciones de Hive como PeakD usan sus propios IDs (p.ej., 'peakd')
ID_OPERACION = 'test-app-python'

# PAYLOAD: Datos que se enviarán en el custom_json
PAYLOAD_JSON = {
    'mensaje': 'Aca alguien va a brindar los perritos a un dolar y es Manuel el dia de hoy. Hay un timestamp que lo corrobora',
}

# json.dumps convierte el diccionario PAYLOAD_JSON en una cadena JSON
JSON_STRING_DATA = json.dumps(PAYLOAD_JSON)

print(f"📡 Enviando custom_json con ID: {ID_OPERACION}")

# Realizar voto
tx = hive.custom_json(
    id=ID_OPERACION,
    json_data=JSON_STRING_DATA,
    required_auths=[],
    required_posting_auths=[username]
)

# Verificación y Salida 
print("✅ Transacción de custom_json enviada con éxito.")
print(f"Transacción ID: {tx['trx_id']}")