FROM ubuntu:22.04

# Package installation without interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Runtime dependencies
RUN apt-get update && apt-get install -y \
    fortune-mod \
    cowsay \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

# Include cowsay binaries in runtime PATH
ENV PATH="/usr/games:${PATH}"

# Application workspace
WORKDIR /app

# Application source
COPY wisecow.sh .

RUN chmod +x wisecow.sh

# Application listener
EXPOSE 4499

# Container entrypoint
CMD ["./wisecow.sh"]
