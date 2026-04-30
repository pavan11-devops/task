FROM python:3.12-alpine
WORKDIR /app
COPY requiremenrs.txt .
RUN pip install -r requiremenrs.txt
COPY . . 
CMD ["python", "app.py"]



