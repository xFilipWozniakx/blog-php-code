# REMEMBER TAKES PAT="TOKEN WITH CONTENTS:READ "
FROM alpine:3.24.4
RUN apk update && apk add --no-cache git bash python3 py3-pip
COPY git-askpass.sh /root 
COPY setup /root 
COPY backup-crypt.py /root 
RUN chmod +x /root/backup-crypt.py
RUN chmod +x /root/git-askpass.sh
RUN chmod +x /root/setup
ENV GIT_ASKPASS="/root/git-askpass.sh"
ENV SHARED_FILES="shared-files"
RUN mkdir /tmp/${SHARED_FILES}
ENV VENV_DIR="/tmp/cypher-venv"
WORKDIR /root
ENTRYPOINT ["/bin/bash","-c", "/root/setup"]


