FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY PrincipalAppData.py . 
COPY funciones.py .

EXPOSE 5050

CMD ["python", "PrincipalAppData.py"]