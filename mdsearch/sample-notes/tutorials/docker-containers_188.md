# Docker Networking

Docker containers communicate through networks:

- **bridge** — default network for standalone containers
- **host** — share host's network stack
- **overlay** — for swarm services
- **none** — no networking

## Creating Custom Networks

```bash
docker network create mynet
docker run --network mynet --name web nginx
docker run --network mynet --name api myapi
```


---

## Related: Linux Commands

# Linux Shell Scripting

## Variables and Loops

```bash
#!/bin/bash
NAME="World"
echo "Hello $NAME"

for file in *.md; do
    echo "Processing $file"
done

while read line; do
    echo "$line"
done <