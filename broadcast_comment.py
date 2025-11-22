import os
from dotenv import load_dotenv
from beem import Hive
from beem.comment import Comment

load_dotenv()

# Variables desde .env
author = os.getenv("AUTHOR")          # autor del post que vas a comentar
permlink = os.getenv("PERMLINK")      # permlink del post original
comment_author = os.getenv("USER")    # tu cuenta (quien comenta)
active_key = os.getenv("ACTIVE_KEY")  # posting key o active key
body = os.getenv("COMMENT")           # texto del comentario

# Inicializar Hive con llaves
hive = Hive(keys=[active_key])

# Comentario al que vamos a responder
post = Comment(f"@{author}/{permlink}")

# Crear comentario con permlink único (importante)
comment_permlink = f"re-{author}-{permlink}"

# Publicar comentario
tx = post.reply(body, title="", author=comment_author, permlink=comment_permlink)

print("✅ Comentario publicado con éxito")
print("TXID:", tx["trx_id"])
