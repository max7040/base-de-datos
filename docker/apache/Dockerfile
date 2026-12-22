# Imagen base: Ubuntu 24.04
FROM ubuntu:24.04

# Instala Apache y limpia la caché de apt para que la imagen pese menos
RUN apt-get update && \
    apt-get install -y apache2 && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Copia nuestra página dentro de la imagen
COPY index.html /var/www/html/index.html

# Documenta que el contenedor escucha en el puerto 80
EXPOSE 80

# Proceso principal: Apache en primer plano (si termina, el contenedor se detiene)
CMD ["apachectl", "-D", "FOREGROUND"]
