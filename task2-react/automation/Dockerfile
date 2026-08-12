FROM mcr.microsoft.com/playwright/python:v1.62.0-noble

WORKDIR /automation

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p reports screenshots

CMD ["python", "main.py"]