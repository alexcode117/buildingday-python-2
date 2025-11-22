import os
from dotenv import load_dotenv
from beem import Hive
from beem.blockchain import Blockchain
from beem.exceptions import BlockDoesNotExistsException

# Cargar variables de entorno
load_dotenv()

# Conectar a Hive
USERNAME = os.getenv("HIVE_USERNAME")  # tu cuenta, opcional para filtrar
hive = Hive()

# Inicializar el stream de bloques (empieza desde el bloque más reciente)
b = Blockchain(mode="head")  # 'head' indica empezar desde el último bloque

print("📡 Escuchando stream de bloques para custom_json de estudiantes...")

try:
    for op in b.stream(opNames=["custom_json"]):
        id_json = op["id"]           # id único del custom_json

        if id_json == "test-app-python":
            print(f"Author: {op['required_posting_auths'][0]}")
            print(f"JSON Data: \n{op['json']}")

except KeyboardInterrupt:
    print("\n🚫 Stream detenido por el usuario")
except BlockDoesNotExistsException:
    print("❌ Error: bloque no existe o conexión interrumpida")


"""
        # 'op' es un dict con los datos de la operación
        id_json = op["id"]           # id único del custom_json
        author = op["required_posting_auths"][0]  # autor de la operación
        json_data = op["json"]       # contenido del custom_json
        timestamp = op["timestamp"]  # hora del bloque

        # Filtrar solo tus estudiantes o algún tag específico
        if "id_json" == "test-app-python":  # supongamos que el JSON incluye "asistencia"
            print(f"\n⏰ {timestamp}")
            print(f"👤 Estudiante: {author}")
            print(f"📝 JSON: {json_data}")
"""