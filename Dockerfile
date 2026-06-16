# Base Python Image
FROM python:3.14-slim


# Prevent Python from buffering stdout and stderr (for real-time logging)
ENV PYTHONUNBUFFERED=1

# MySQL client build dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    pkg-config \
    default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory inside the container
WORKDIR /app


# Copy dependencies configuration
COPY requirements.txt .


# Install Python packages
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt



# Copy the rest of the project source code
COPY . .


# Django port
EXPOSE 8000

# Copy the entrypoint script into the container
COPY entrypoint.sh .

# Grant execute permissions to the entrypoint script
RUN chmod +x entrypoint.sh

# Run the entrypoint script to start the application
CMD ["./entrypoint.sh"]