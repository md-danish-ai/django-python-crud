# Base Python Image
FROM python:3.14-slim


# Python logs ko buffer nahi karega
ENV PYTHONUNBUFFERED=1

# MySQL client build dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    pkg-config \
    default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

# Container ke andar project folder
WORKDIR /app


# Dependencies copy
COPY requirements.txt .


# Install Python packages
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt



# Project source copy
COPY . .


# Django port
EXPOSE 8000


COPY entrypoint.sh .

RUN chmod +x entrypoint.sh

CMD ["./entrypoint.sh"]