from faker import Faker
import random
import csv

fake = Faker('es_ES')

ciudades = [
    "Lima","Puno","Cusco","Arequipa","Tacna",
    "Juliaca","Moquegua","Ica","Piura","Trujillo"
]

departamentos = [
    "Lima","Puno","Cusco","Arequipa","Tacna",
    "Moquegua","Ica","Piura","La Libertad"
]

estados = [
    "Soltero",
    "Casado",
    "Divorciado",
    "Viudo"
]

with open("empleados.csv","w",newline="",encoding="utf8") as f:

    writer = csv.writer(f)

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

    for i in range(1000000):

        dni = str(random.randint(10000000,99999999))

        nombre = fake.first_name()

        apellido = fake.last_name()

        correo = f"{nombre.lower()}.{apellido.lower()}{i}@gmail.com"

        telefono = "9"+str(random.randint(10000000,99999999))

        ciudad = random.choice(ciudades)

        departamento = random.choice(departamentos)

        sexo = random.choice(["M","F"])

        estado = random.choice(estados)

        nacimiento = fake.date_between(
            start_date="-60y",
            end_date="-18y"
        )

        ingreso = fake.date_between(
            start_date="-20y",
            end_date="today"
        )

        sueldo = round(random.uniform(1500,12000),2)

        experiencia = random.randint(0,40)

        observaciones = fake.text(max_nb_chars=500)

        writer.writerow([
            dni,
            nombre,
            apellido,
            correo,
            telefono,
            ciudad,
            departamento,
            sexo,
            estado,
            nacimiento,
            ingreso,
            sueldo,
            experiencia,
            observaciones
        ])

print("Archivo generado.")