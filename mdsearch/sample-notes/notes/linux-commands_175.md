# Linux Commands

## File Operations

```bash
ls -la              # list all files with details
find . -name "*.md" # find markdown files
grep -r "pattern" . # recursive search
chmod 755 script.sh # change permissions
```

## Process Management

```bash
ps aux              # list all processes
top                 # interactive process viewer
kill -9 PID         # force kill
nohup cmd &         # run in background
```

## Text Processing

```bash
awk '{print $1}' file
sed 's/old/new/g' file
sort | uniq -c | sort -rn
```


---

## Related: Docker Containers

# Docker Networking

Docker containers communicate through networks:

- **bridge** — default network for standalone containers
- **host** — share host's network stack
- **overlay** — for swarm service