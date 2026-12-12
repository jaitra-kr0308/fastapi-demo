FROM python:3.12-alpine

RUN addgroup -g 1001 -S appgroup
RUN adduser -u 1001 -S appuser -G appgroup

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

RUN chown -R 1001:1001 /app

USER 1001:1001

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

