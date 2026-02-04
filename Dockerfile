FROM python:3.10

WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Upgrade pip first
RUN python -m pip install --upgrade pip

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy rest of the app
COPY . .

EXPOSE 5000

CMD ["python", "app.py"]

