# Kubernetes Notes

## Core Concepts

- **Pod**: Smallest deployable unit
- **Service**: Stable network endpoint
- **Deployment**: Manages pod replicas
- **ConfigMap/Secret**: Configuration data
- **Ingress**: External HTTP routing

## kubectl Commands

```bash
kubectl get pods
kubectl describe pod my-pod
kubectl logs my-pod
kubectl exec -it my-pod -- /bin/sh
kubectl apply -f deployment.yaml
kubectl rollout status deployment/my-app
```

## Deployment Example

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-app
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: nginx:latest
        ports:
        - containerPort: 80
```
