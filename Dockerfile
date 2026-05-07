FROM python:3.11-slim
WORKDIR /boiko
COPY . /boiko/
CMD ["/bin/bash"]