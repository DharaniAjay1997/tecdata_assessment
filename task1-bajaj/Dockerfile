FROM mcr.microsoft.com/playwright/python:v1.62.0-noble

WORKDIR /automation

ENV PYTHONUNBUFFERED=1
ENV DISPLAY=:99

RUN apt-get update && \
    apt-get install -y \
        xvfb \
        x11vnc \
        fluxbox \
        && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p \
    /automation/reports \
    /automation/screenshots

COPY docker/start.sh /start.sh

RUN chmod +x /start.sh

ENTRYPOINT ["/start.sh"]