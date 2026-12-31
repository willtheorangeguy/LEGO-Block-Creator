# syntax=docker/dockerfile:1

FROM python:3
RUN useradd --create-home --shell /bin/bash app_user
WORKDIR /home/app_user
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
USER app_user
RUN mkdir -p /home/app_user/.lego-block-creator
COPY . .
CMD ["bash"]
