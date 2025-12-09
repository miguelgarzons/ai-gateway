FROM python:3.12-slim

WORKDIR /app

# instalar dependencias del sistema si necesitas
RUN apt-get update && apt-get install -y build-essential

# copiar requirements
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]
