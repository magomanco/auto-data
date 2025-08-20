FROM python:3.11-slim
WORKDIR /app
COPY data_center_autocurativo.py .
CMD ["python", "data_center_autocurativo.py"]
