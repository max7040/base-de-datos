import csv
import random
from datetime import datetime, timedelta
from faker import Faker

fake = Faker('es_ES')

ciudades = [
    "Lima", "Puno", "Cusco", "Arequipa", "Tacna",
    "Juliaca", "Moquegua", "Ica", "Piura", "Trujillo"
]

departamentos = [
    "Lima", "Puno", "Cusco", "Arequipa", "Tacna",
    "Moquegua", "Ica", "Piura", "La Libertad"
]

estados = [
    "Soltero", "Casado", "Divorciado", "Viudo"
]

print("Preparando pools de datos...")
# Pre-generamos muestras para agilizar el proceso masivo
nombres_pool = [fake.first_name() for _ in range(500)]
apellidos_pool = [fake.last_name() for _ in range(500)]
textos_pool = [fake.text(max_nb_chars=100) for _ in range(200)]

print("Generando archivo CSV optimizado (1,000,000 registros)...")

batch_size = 10000  # Escribe en bloques para mayor velocidad
total_records = 1000000

with open("empleados.csv", "w", newline="", encoding="utf8") as f:
    writer = csv.writer(f)
    
    # Escribir cabecera
    writer.writerow([
        "dni",
        "nombres",
        "apellidos",
        "correo",
        "telefono",
        "ciudad",
        "departamento",
        "sexo",
        "estado_civil",
        "fecha_nacimiento",
        "fecha_ingreso",
        "sueldo",
        "experiencia",
        "observaciones"
    ])

    batch = []
    base_nac = datetime.now() - timedelta(days=60*365)
    base_ing = datetime.now() - timedelta(days=20*365)

    for i in range(total_records):
        dni = str(random.randint(10000000, 99999999))
        nombre = random.choice(nombres_pool)
        apellido = random.choice(apellidos_pool)
        correo = f"{nombre.lower()}.{apellido.lower()}{i}@gmail.com"
        telefono = "9" + str(random.randint(10000000, 99999999))
        ciudad = random.choice(ciudades)
        departamento = random.choice(departamentos)
        sexo = random.choice(["M", "F"])
        estado = random.choice(estados)
        
        # Generación rápida de fechas con timedelta
        nacimiento = (base_nac + timedelta(days=random.randint(0, 42*365))).strftime("%Y-%m-%d")
        ingreso = (base_ing + timedelta(days=random.randint(0, 20*365))).strftime("%Y-%m-%d")
        
        sueldo = round(random.uniform(1500, 12000), 2)
        experiencia = random.randint(0, 40)
        observaciones = random.choice(textos_pool)

        batch.append([
            dni, nombre, apellido, correo, telefono,
            ciudad, departamento, sexo, estado,
            nacimiento, ingreso, sueldo, experiencia, observaciones
        ])

        # Guardar en bloques en el archivo
        if len(batch) >= batch_size:
            writer.writerows(batch)
            batch = []
            print(f"Progreso: {i + 1} registros generados...")

    if batch:
        writer.writerows(batch)

print("¡Archivo de 1,000,000 de registros generado con éxito!")