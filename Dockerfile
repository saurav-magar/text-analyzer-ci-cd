# Creating custom docker image 

FROM python:3.14

WORKDIR /app 

COPY text_analyzer.py main.py /app

CMD ["python", "/app/main.py"]