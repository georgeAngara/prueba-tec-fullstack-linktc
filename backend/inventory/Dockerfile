FROM python:3.11-slim

WORKDIR /app

# Copiar librerías comunes
COPY common /app/common

# Copiar requirements del servicio inventory
COPY inventory/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código del microservicio inventory
COPY inventory/app /app/app

ENV PYTHONPATH=/app
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
