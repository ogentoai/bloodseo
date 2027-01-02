# docker build -t bloodseo . && docker run -p 7778:7778 -v bloodseo:/data bloodseo
FROM debian:13-slim AS get
ARG VERSION=0.1.2
RUN apt-get update -qq && apt-get install -yqq --no-install-recommends curl ca-certificates >/dev/null
WORKDIR /get
RUN name=bloodseo-linux-$([ "$(uname -m)" = aarch64 ] && echo arm64 || echo x64) && from=https://github.com/ogentoai/bloodseo/releases/download/v$VERSION && \
    curl -fsSL -O "$from/$name.tar.gz" -O "$from/SHA256SUMS" && sha256sum -c --ignore-missing SHA256SUMS && tar xzf "$name.tar.gz" --strip-components=1

FROM debian:13-slim
# curl carries the questions to treg and DataForSEO.
RUN apt-get update -qq && apt-get install -yqq --no-install-recommends curl ca-certificates >/dev/null && rm -rf /var/lib/apt/lists/*
COPY --from=get /get/bloodseo /usr/local/bin/bloodseo
RUN useradd --system --home-dir /data --create-home bloodseo
USER bloodseo
VOLUME /data
EXPOSE 7778
CMD ["bloodseo", "--public", "--data", "/data"]
