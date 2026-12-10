FROM python:3.14
WORKDIR /app
COPY src/requirements.txt /app/src/requirements.txt
RUN pip install -r src/requirements.txt
COPY src/app.py /app/src/app.py
EXPOSE 8080
WORKDIR /app/src
CMD ["python", "app.py"]

