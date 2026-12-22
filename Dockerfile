FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

# SageMaker starts the container with the argument "serve",
# so we create a command called "serve" that launches the API.
RUN printf '#!/bin/sh\nexec uvicorn main:app --host 0.0.0.0 --port 8080\n' > /usr/local/bin/serve \
    && chmod +x /usr/local/bin/serve

EXPOSE 8080

CMD ["serve"]