# This file is the recipe Docker follows to build our app's "image".

# Start from a small ready-made Linux box that already has Python.
FROM python:3.13-slim

# All our files will live in the /app folder inside the box.
WORKDIR /app

# Install the libraries first. Docker remembers this step, so rebuilding is faster.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy our own code and web pages into the box.
COPY core ./core
COPY app ./app
COPY web ./web

# The server listens on port 8000.
EXPOSE 8000

# The command that runs when the box starts.
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]