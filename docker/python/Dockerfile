FROM python:3.12-slim
WORKDIR /app
# Primero solo requirements.txt: así Docker reutiliza la capa de pip si el código cambia
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
CMD ["python", "app.py"]
