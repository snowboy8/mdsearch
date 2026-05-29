# DevOps Practices

## CI/CD Pipeline

1. **Code** → commit to repository
2. **Build** → compile and package
3. **Test** → automated testing
4. **Deploy** → staging/production
5. **Monitor** → observe and alert

## Tools

- **Jenkins**: Traditional CI server
- **GitHub Actions**: Cloud-native CI/CD
- **GitLab CI**: Integrated with GitLab
- **ArgoCD**: GitOps for Kubernetes

## Infrastructure as Code

```hcl
# Terraform example
resource "aws_instance" "web" {
    ami           = "ami-12345678"
    instance_type = "t2.micro"

    tags = {
        Name = "web-server"
    }
}
```
