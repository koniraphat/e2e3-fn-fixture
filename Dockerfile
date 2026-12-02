FROM python:3.13-alpine
WORKDIR /app
COPY server.py .
ENV REV=r1
USER 1000
EXPOSE 8080
CMD ["python", "-u", "server.py"]
