import platform
from datetime import datetime

print("Hola desde Python en Docker")
print("Sistema operativo:", platform.system())
print("Versión de Python:", platform.python_version())
print("Fecha y hora:", datetime.now())
