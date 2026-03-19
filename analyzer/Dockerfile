FROM python:3.9-slim

WORKDIR /app

# install kubectl
RUN apt-get update && apt-get install -y curl \
 && curl -LO "https://dl.k8s.io/release/v1.30.0/bin/linux/amd64/kubectl" \
 && install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl

COPY analyzer.py .

CMD ["python", "analyzer.py"]