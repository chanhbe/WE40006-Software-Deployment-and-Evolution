FROM python:3.11-slim
WORKDIR /app
COPY webapp.py .
RUN pip install flask
EXPOSE 5000
CMD ["python", "webapp.py"]