from beem import Hive
from beem.account import Account

# Conectar a Hive
h = Hive()

# Obtener y mostrar el balance de la cuenta
acc = Account("mclarenf11", blockchain_instance=h)

print("Balance de la cuenta es:")
print(acc.get_balance("available", "HIVE"))
