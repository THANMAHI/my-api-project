# Dockerfile

# Stage 1: Build dependencies
FROM python:3.10-slim-bookworm as builder

WORKDIR /app

# Install build tools
RUN apt-get update && apt-get install -y gcc

COPY requirements.txt .
# Create the wheels (compiled packages)
RUN pip wheel --no-cache-dir --wheel-dir=/wheels -r requirements.txt

# Stage 2: Final image
FROM python:3.10-slim-bookworm

WORKDIR /app

# Copy the compiled wheels from the builder
COPY --from=builder /wheels /wheels

# --- CHANGED: We removed the line copying uvicorn binary here ---

# Install the dependencies from the wheels
# This step AUTOMATICALLY creates the 'uvicorn' command in the system
RUN pip install --no-cache /wheels/*

# Copy the source code
COPY . /app

# Expose the port
EXPOSE 8000

# Command to run the app
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]