FROM python:3.9-slim

# Install dependencies
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY service/ ./service/

# Run as a non-root user (required by OpenShift)
RUN useradd --uid 1001 appuser && chown -R appuser /app
USER 1001

ENV PORT=8080
EXPOSE $PORT
CMD ["gunicorn", "--bind=0.0.0.0:8080", "--log-level=info", "service:app"]
