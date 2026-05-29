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

func main() {
    http.HandleFunc("/", handler)
    http.ListenAndServe(":8080", nil)
}
```

## Gin Framework

```go
router := gin.Default()
router.GET("/users/:id", func(c *gin.Context) {
    id := c.Param("id")
    c.JSON(200, gin.H{"id": id})
})
router.Run(":8080")
```


---

## Related: Git Version Control

# Git Commands

## Basic Workflow

```bash
git init
git add .
git commit -m "Initial commit"
git push -u origin main
```

## Branching

```bash
git branch feature
git checkout feature
git merge featur