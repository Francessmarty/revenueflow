FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd -m -u 10001 demo && mkdir runtime && chown demo runtime
COPY engine/ engine/
COPY sql/ sql/
COPY samples/ samples/
COPY .streamlit/ .streamlit/
COPY main.py dashboard.py ./
USER demo
CMD ["python","main.py"]
