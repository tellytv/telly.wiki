### docker run

```
docker run -d \
  --name='telly' \
  --net='bridge' \
  -e TZ="America/Chicago" \
  -p '6077:6077/tcp' \
  -v /host/path/to/telly.config.toml:/etc/telly/telly.config.toml \
  --restart unless-stopped \
  tellytv/telly:dev-ffmpeg
```
### docker-compose

```
telly:
  image: tellytv/telly:dev-ffmpeg
  ports:
    - "6077:6077"
  environment:
    - TZ=Europe/Amsterdam
  volumes:
    - /host/path/to/telly.config.toml:/etc/telly/telly.config.toml
  restart: unless-stopped
```

# Walkthroughs

- [[Docker|Running Telly: Docker with config file]]
    - [[Mac OS X|Docker Walkthrough: Mac OS X with config file]]
    - [[Linux|Docker Walkthrough: Linux with config file]]
    - [[Windows|Docker Walkthrough: Windows with config file]]
    - [[UNRAID|Docker Walkthrough: UNRAID with config file]]
    - [[CloudBox|Docker Walkthrough: CloudBox with config file]]
    - [[NAS - Synology|Docker Walkthrough: Synology NAS with config file]]
    - [[NAS|Docker Walkthrough: NAS with config file]]
