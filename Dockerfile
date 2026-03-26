# Using official python 3.11 slim image
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy dependency file and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy logic
COPY . .

# Expose Space deployment port
EXPOSE 7860

# Command to launch the API server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]
