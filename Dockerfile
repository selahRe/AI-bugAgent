FROM python:3.14

WORKDIR /src
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
# ENV GITLAB_URL=https://gitlab.com
# ENV REQUEST_TIMEOUT=30
# ENV REQUEST_RETRY=3

# default startup command
CMD ["python", "main.py"]
