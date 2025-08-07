# Use the official Python image.
# https://hub.docker.com/_/python
FROM python:3.9-slim

# Set environment variables for Docker
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set the working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip && \
    pip install -r /app/requirements.txt

# Copy project files
COPY . /app/

# Expose port and run app
EXPOSE 8501
CMD ["streamlit", "run", "app/app.py"]

