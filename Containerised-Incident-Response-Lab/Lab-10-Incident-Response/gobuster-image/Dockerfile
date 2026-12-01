FROM alpine:3.19
RUN apk add --no-cache ca-certificates wget \
 && wget -qO /tmp/g.tgz https://github.com/OJ/gobuster/releases/download/v3.6.0/gobuster_Linux_x86_64.tar.gz \
 && tar -xzf /tmp/g.tgz -C /usr/local/bin gobuster && rm /tmp/g.tgz
ENTRYPOINT ["gobuster"]
