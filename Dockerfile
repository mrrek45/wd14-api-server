FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    && rm -rf /var/lib/apt/lists/*

# Clone the corkborg wd14-tagger-standalone
RUN git clone https://github.com/corkborg/wd14-tagger-standalone.git tagger

# Install Python dependencies for the tagger
RUN cd tagger && \
    pip install -r requirements.txt

# Install our FastAPI wrapper dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy our FastAPI app
COPY app.py .

# Set working directory to tagger folder (where run.py is)
WORKDIR /app/tagger

# Expose port
EXPOSE 8019

# Run the FastAPI server
CMD ["python", "/app/app.py"]
