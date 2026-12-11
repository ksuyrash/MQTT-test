
FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir mysql-connector-python \

&& pip install --no-cache-dir --no-compile --target /sender paho-mqtt==2.1.0

COPY publisher.py /sender/__main__.py

RUN python -m zipapp /sender -o /app/publisher.pyz

ENV PYTHONPATH=/sender

COPY collector.py /app/collector.py

CMD ["python", "-u", "/app/collector.py"]

