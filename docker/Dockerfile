FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --upgrade pip && pip install .
EXPOSE 8000
CMD ["logsentinel", "run", "--config", "config.yml"]