FROM python:3.13-slim
WORKDIR /srv/backend
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY alembic.ini entrypoint.sh ./
COPY alembic ./alembic
COPY app ./app
EXPOSE 8000
ENTRYPOINT ["sh", "entrypoint.sh"]
