# Imagen base de Python
FROM python:3.11

# Carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copiar dependencias e instalarlas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del proyecto (app.py, modelo, etc.)
COPY . .

# Exponer el puerto de Flask
EXPOSE 5000

# Comando para iniciar la API
CMD ["python", "api.py"]
