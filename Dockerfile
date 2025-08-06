FROM python:3.11

WORKDIR /usr/src/app

RUN apt-get update && apt-get install -y default-mysql-client && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN pip install -r requirements.txt
COPY . .

RUN chmod +x entrypoint.sh
RUN chmod +x start_celery_worker.sh
RUN chmod +x wait-for-it.sh
