FROM python:3.12-slim
WORKDIR /app
COPY server.py .
COPY init.sql .
RUN mkdir -p /data
EXPOSE 5001
CMD ["python", "server.py"]