# docker-compose
# version: '3'
#
# services:
#
#   web:
#     build: .
#     command: >
#       bash -c "./manage.py collectstatic --noinput && ./manage.py makemigrations && ./manage.py migrate && gunicorn -b 0.0.0.0:8000 core.wsgi:application"
#     volumes:
#       - .:/app
#       - static_volume:/app/static
#       - media_volume:/app/media
#     ports:
#       - "8000:8000"
#     depends_on:
#       - db
#
#   db:
#     image: postgres:latest
#     restart: always
#     environment:
#       POSTGRES_DB: postgres
#       POSTGRES_USER: postgres
#       POSTGRES_PASSWORD: postgres
#     volumes:
#       - postgres_data:/var/lib/postgresql/data
#
#   nginx:
#     build: ./nginx
#     ports:
#       - "80:80"
#     volumes:
#       - static_volume:/app/static
#       - media_volume:/app/media
#     depends_on:
#       - web
#
# volumes:
#   postgres_data:
#   static_volume:
#   media_volume:

# docker
# FROM python:3.12
#
# ENV PYTHONUNBUFFERED=1
#
# WORKDIR /app
#
# COPY req.txt /app/
# RUN pip install --upgrade pip && \
#     pip install -r req.txt
#
# COPY nginx/nginx.conf /etc/nginx/conf.d/
#
# COPY . /app/

# nginx-docker
# FROM nginx:latest
#
# COPY nginx.conf /etc/nginx/conf.d/default.conf
# ngnix-ngnix
# server {
#
#     listen 80;
#         server_name _;
#
#     location / {
#         proxy_pass http://web:8000;
#         proxy_set_header Host $host;
#         proxy_set_header X-Real-IP $remote_addr;
#         proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
#         proxy_set_header X-Forwarded-Proto $scheme;
#         client_max_body_size 100M;
#     }
#
#     location /static/ {
#         alias /app/static/;
#     }
#
#     location /media/ {
#         alias /app/media/;
#     }
# }

ДЕПЛОЙД НА AWS
# 1. создаем instans
# 2. git clone
# 3.sudo apt update
# sudo apt upgrade
# 4. установка докера
# sudo curl -L "https://github.com/docker/compose/releases/download/1.29.2/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
# sudo chmod +x /usr/local/bin/docker-compose
# docker-compose --version
# sudo apt install apt-transport-https ca-certificates curl software-properties-common
# curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo apt-key add -
# sudo add-apt-repository "deb [arch=amd64] https://download.docker.com/linux/ubuntu focal stable"
# apt-cache policy docker-ce
# sudo apt install docker-ce
# sudo systemctl status docker
# 5. заходим в папку проекта
# cd nameproject
# 6. создаем .env
# nano .env
# 7.chmod +x manage.py
# 8.sudo docker-compose up --build -d
# 9. создать суперпользователя:
# sudo docker-compose exec web bash
# ./manage.py createsuperuser
# exit
#
# Примечание:
# если выходит ошибка нужно перезапустить контейнеры:
# sudo docker-compose down
# sudo docker-compose up --build -d
# посмотреть логи :
# sudo docker-compose logs
# посмотреть какой контейнер работает:
# sudo docker ps