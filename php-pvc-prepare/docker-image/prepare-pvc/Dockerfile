# REMEMBER TAKES PAT="TOKEN WITH CONTENTS:READ && AGE PRIVATE KEY IN ENV VARIABLES 
FROM alpine:3.24.4
RUN apk update && apk add git bash age tree
COPY git-askpass.sh /root 
COPY setup /root 
RUN chmod +x /root/git-askpass.sh
RUN chmod +x /root/setup
ENV GIT_ASKPASS="/root/git-askpass.sh"
ENV SHARED_FILES="shared-files"
RUN mkdir /tmp/${SHARED_FILES}

WORKDIR /root
ENTRYPOINT ["/bin/bash","-c", "/root/setup"]



