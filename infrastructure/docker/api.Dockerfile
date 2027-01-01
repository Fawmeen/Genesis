FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY apps/api ./apps/api
COPY packages ./packages
USER 10001:10001
ENV PYTHONDONTWRITEBYTECODE=1
CMD ["python","-m","uvicorn","apps.api.main:app","--host","0.0.0.0","--port","8000"]
