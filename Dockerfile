FROM python:3.10-slim
WORKDIR /test_authorization/
COPY requirements.txt .
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
    wget \
    gnupg2 \
    libglib2.0-0 \
    libgobject-2.0-0 \
    libnspr4 \
    libnss3 \
    libdbus-1-3 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libexpat1 \
    libatspi2.0-0 \
    libx11-6 \
    libxcomposite1 \
    libxdamage1 \
    libxext6 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libxcb1 \
    libxkbcommon0 \
    libasound2 \
    fonts-liberation \
    && rm -rf /var/lib/apt/lists/*
RUN pip install -r requirements.txt
RUN python -m playwright install chromium
COPY . /test_authorization/
CMD ["python", "-m", "pytest", "-s", "--alluredir=allure-results/", "/test_authorization/tests/"]
