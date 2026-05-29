# Cloud Computing

## AWS Services

- **EC2**: Virtual servers
- **S3**: Object storage
- **Lambda**: Serverless functions
- **RDS**: Managed databases
- **ECS/EKS**: Container orchestration

## Cost Optimization

1. Use Reserved Instances for predictable workloads
2. Auto-scaling to match demand
3. S3 lifecycle policies
4. Right-size instances
5. Use Spot Instances for fault-tolerant workloads


---

## Related: Go Programming

# Go Web Server

## net/http

```go
package main

import (
    "fmt"
    "net/http"
)

func handler(w http.ResponseWriter, r *http.Request) {
    fmt.Fprintf(w, "Hello, %s!", r.URL.Path[1:])
}

func m