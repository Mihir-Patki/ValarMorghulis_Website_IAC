# ==========================================
# STAGE 1: BUILDER
# ==========================================
FROM python:3.14-slim AS builder

WORKDIR /builder

#create an isolated python environment

RUN python -m venv /opt/venv

#use the virtual environment

ENV PATH="/opt/venv/bin:$PATH"

#Copy dependency definitions

COPY requirements.txt .

#install dependencies

RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir -r requirements.txt

# ==========================================
# STAGE 2: PRODUCTION RUNTIME
# ==========================================

FROM python:3.14-slim AS runtime

WORKDIR /app

#pyhton runtime optimization

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH"

# Copy dependencies from builder stage

COPY --from=builder /opt/venv /opt/venv

# Copy application files

COPY app.py .
COPY templates/ ./templates/

# Create a non-root application user

RUN useradd --system --uid 10001 --no-create-home appuser \
    && chown -R appuser:appuser /app


# Run application without root privileges
USER appuser

# Application port
EXPOSE 8080

# Container health monitoring
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health', timeout=3)" || exit 1

# Start application using Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "2", "--access-logfile", "-", "--error-logfile", "-", "--no-control-socket", "app:app"]