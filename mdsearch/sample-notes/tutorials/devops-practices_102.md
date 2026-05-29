# Monitoring and Observability

## Three Pillars

1. **Metrics**: CPU, memory, request rate, error rate
2. **Logs**: Application and system logs
3. **Traces**: Distributed request tracking

## Tools

- **Prometheus**: Metrics collection and alerting
- **Grafana**: Visualization dashboards
- **ELK Stack**: Elasticsearch + Logstash + Kibana
- **Jaeger**: Distributed tracing

## Key Metrics

- Request latency (p50, p95, p99)
- Error rate (5xx responses)
- Saturation (CPU, memory, disk usage)
- Throughput (requests per second)


---

## Related: Docker Containers

# Docker Networking

Docker containers communicate through networks:

- **bridge** — default network for standalone containers
- **host** — share host's network stack
- **overlay** — for swarm service