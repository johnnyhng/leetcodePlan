# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container at /app
COPY backend/requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the backend application code into the container at /app
COPY backend /app

# Set environment variables
ENV FLASK_ENV=production \
    PORT=4000 \
    MONGO_URL=mongodb://db:27017/leetcode \
    SEED_ON_START=true

# Make port 4000 available to the world outside this container
EXPOSE 4000

# Define environment variable
ENV NAME World

# Run app.py when the container launches
CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:4000", "app:app"]
