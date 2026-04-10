# Use a lightweight Python image
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /app

# Copy all your files into the container
COPY . .

# Install the necessary libraries
# Note: We include 'openenv' so the validation tools work
RUN pip install --no-cache-dir pydantic openenv pandas

# Hugging Face Spaces usually listen on port 7860
EXPOSE 7860

# For now, we will just run a simple check to see if the env loads
# In a full deployment, this might start an API server
CMD ["python", "main.py"]