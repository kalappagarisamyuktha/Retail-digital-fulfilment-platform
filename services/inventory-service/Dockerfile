
# Stage 1: Install Python dependencies
FROM python:3.12-slim AS builder

WORKDIR /build

COPY requirements.txt .

RUN pip install --no-cache-dir \
    --prefix=/install \
    -r requirements.txt


# Stage 2: Create the runtime image
FROM python:3.12-slim AS runtime

WORKDIR /app

# Copy only installed dependencies
COPY --from=builder /install /usr/local

# Copy application source code
COPY app/ ./app/

# Run as a non-root user
RUN useradd --create-home appuser \
    && chown -R appuser:appuser /app

USER appuser

EXPOSE 5000

CMD ["python", "app/main.py"]
