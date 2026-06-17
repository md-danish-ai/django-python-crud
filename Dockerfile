# ─────────────────────────────────────────────────
# Stage 1: Builder — compile heavy dependencies
# gcc aur build tools sirf yahan use honge
# ─────────────────────────────────────────────────
FROM python:3.14-slim AS builder

# Build-time dependencies (mysql compile karne ke liye)
RUN apt-get update && apt-get install -y \
    gcc \
    pkg-config \
    default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Requirements copy karo aur /install prefix me install karo
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


# ─────────────────────────────────────────────────
# Stage 2: Final — clean image, no build tools
# Sirf compiled packages aur source code copy karenge
# ─────────────────────────────────────────────────
FROM python:3.14-slim

# Prevent Python from buffering stdout/stderr (real-time logs)
ENV PYTHONUNBUFFERED=1

# Sirf runtime library chahiye (gcc nahi!)
RUN apt-get update && apt-get install -y \
    default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

# Stage 1 se compiled Python packages copy karo
COPY --from=builder /install /usr/local

# Working directory set karo
WORKDIR /app

# Source code copy karo (.dockerignore unwanted files skip karega)
COPY . .

# Entrypoint script ko executable banao
RUN chmod +x entrypoint.sh

# Django port expose karo
EXPOSE 8000

# App start karo
CMD ["./entrypoint.sh"]