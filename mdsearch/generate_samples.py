"""Generate sample markdown notes for testing mdsearch."""

import random
from pathlib import Path

SAMPLE_NOTES_DIR = Path(__file__).parent / "sample-notes"

TOPICS = [
    "Python Programming",
    "JavaScript Development",
    "Docker Containers",
    "Git Version Control",
    "Linux Commands",
    "Database Design",
    "REST API Design",
    "Machine Learning",
    "Cloud Computing",
    "Cybersecurity",
    "DevOps Practices",
    "Kubernetes Orchestration",
    "Rust Language",
    "Go Programming",
    "TypeScript Tips",
    "React Framework",
    "Data Structures",
    "Algorithm Notes",
    "Networking Basics",
    "Project Management",
]

PYTHON_CONTENTS = [
    "# Python Tips\n\nPython is a versatile programming language. Here are some tips:\n\n## List Comprehensions\n\n```python\nsquares = [x**2 for x in range(10)]\n```\n\n## Dictionary Methods\n\n```python\nd = {'a': 1, 'b': 2}\nd.get('c', 'default')  # Returns 'default'\n```\n\n## Decorators\n\nDecorators in Python allow you to modify function behavior:\n\n```python\ndef my_decorator(func):\n    def wrapper():\n        print('Before')\n        func()\n        print('After')\n    return wrapper\n```\n",
    "# Python Data Science\n\nUsing pandas and numpy for data analysis:\n\n```python\nimport pandas as pd\nimport numpy as np\n\ndf = pd.read_csv('data.csv')\ndf.describe()\n```\n\n## Visualization with matplotlib\n\n```python\nimport matplotlib.pyplot as plt\nplt.plot(df['x'], df['y'])\nplt.show()\n```\n\n## Machine Learning with scikit-learn\n\n```python\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\n```\n",
    "# Python Web Development\n\n## Flask\n\n```python\nfrom flask import Flask\napp = Flask(__name__)\n\n@app.route('/')\ndef hello():\n    return 'Hello World'\n```\n\n## FastAPI\n\n```python\nfrom fastapi import FastAPI\napp = FastAPI()\n\n@app.get('/')\nasync def root():\n    return {'message': 'Hello'}\n```\n\n## Django\n\nDjango is a high-level Python web framework that encourages rapid development.\n",
    "# Python Async Programming\n\n## asyncio basics\n\n```python\nimport asyncio\n\nasync def main():\n    print('Hello')\n    await asyncio.sleep(1)\n    print('World')\n\nasyncio.run(main())\n```\n\n## aiohttp\n\nFor async HTTP requests, use aiohttp:\n\n```python\nimport aiohttp\nasync with aiohttp.ClientSession() as session:\n    async with session.get(url) as response:\n        data = await response.json()\n```\n",
]

JS_CONTENTS = [
    "# JavaScript Notes\n\n## Arrow Functions\n\n```javascript\nconst add = (a, b) => a + b;\n```\n\n## Promises and Async/Await\n\n```javascript\nasync function fetchData() {\n    const response = await fetch(url);\n    const data = await response.json();\n    return data;\n}\n```\n\n## Destructuring\n\n```javascript\nconst { name, age } = person;\nconst [first, ...rest] = array;\n```\n",
    "# React Hooks\n\n## useState\n\n```jsx\nconst [count, setCount] = useState(0);\n```\n\n## useEffect\n\n```jsx\nuseEffect(() => {\n    document.title = `Count: ${count}`;\n}, [count]);\n```\n\n## Custom Hooks\n\nCreate reusable logic with custom hooks:\n\n```jsx\nfunction useLocalStorage(key, initialValue) {\n    const [value, setValue] = useState(() => {\n        return JSON.parse(localStorage.getItem(key)) ?? initialValue;\n    });\n    return [value, setValue];\n}\n```\n",
    "# TypeScript Tips\n\n## Type Guards\n\n```typescript\nfunction isString(value: unknown): value is string {\n    return typeof value === 'string';\n}\n```\n\n## Generic Types\n\n```typescript\nfunction identity<T>(arg: T): T {\n    return arg;\n}\n```\n\n## Utility Types\n\n- `Partial<T>` — all properties optional\n- `Required<T>` — all properties required\n- `Pick<T, K>` — pick specific properties\n- `Omit<T, K>` — omit specific properties\n",
]

DOCKER_CONTENTS = [
    "# Docker Essentials\n\n## Building Images\n\n```dockerfile\nFROM python:3.11-slim\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY . .\nCMD [\"python\", \"app.py\"]\n```\n\n## Docker Compose\n\n```yaml\nversion: '3.8'\nservices:\n  web:\n    build: .\n    ports:\n      - \"8000:8000\"\n  db:\n    image: postgres:15\n    environment:\n      POSTGRES_PASSWORD: secret\n```\n\n## Useful Commands\n\n```bash\ndocker build -t myapp .\ndocker run -p 8000:8000 myapp\ndocker-compose up -d\n```\n",
    "# Docker Networking\n\nDocker containers communicate through networks:\n\n- **bridge** — default network for standalone containers\n- **host** — share host's network stack\n- **overlay** — for swarm services\n- **none** — no networking\n\n## Creating Custom Networks\n\n```bash\ndocker network create mynet\ndocker run --network mynet --name web nginx\ndocker run --network mynet --name api myapi\n```\n",
]

GIT_CONTENTS = [
    "# Git Commands\n\n## Basic Workflow\n\n```bash\ngit init\ngit add .\ngit commit -m \"Initial commit\"\ngit push -u origin main\n```\n\n## Branching\n\n```bash\ngit branch feature\ngit checkout feature\ngit merge feature\ngit branch -d feature\n```\n\n## Undo Changes\n\n```bash\ngit checkout -- file.txt       # undo working dir changes\ngit reset HEAD file.txt        # unstage\ngit revert HEAD                # create undo commit\ngit reset --soft HEAD~1        # undo commit, keep changes\n```\n",
    "# Git Advanced\n\n## Rebasing\n\n```bash\ngit rebase main\n# Interactive rebase\ngit rebase -i HEAD~3\n```\n\n## Stashing\n\n```bash\ngit stash\ngit stash list\ngit stash pop\n```\n\n## Cherry-picking\n\n```bash\ngit cherry-pick abc123\n```\n\n## Submodules\n\n```bash\ngit submodule add https://github.com/user/repo.git libs/repo\ngit submodule update --init --recursive\n```\n",
]

LINUX_CONTENTS = [
    "# Linux Commands\n\n## File Operations\n\n```bash\nls -la              # list all files with details\nfind . -name \"*.md\" # find markdown files\ngrep -r \"pattern\" . # recursive search\nchmod 755 script.sh # change permissions\n```\n\n## Process Management\n\n```bash\nps aux              # list all processes\ntop                 # interactive process viewer\nkill -9 PID         # force kill\nnohup cmd &         # run in background\n```\n\n## Text Processing\n\n```bash\nawk '{print $1}' file\nsed 's/old/new/g' file\nsort | uniq -c | sort -rn\n```\n",
    "# Linux Shell Scripting\n\n## Variables and Loops\n\n```bash\n#!/bin/bash\nNAME=\"World\"\necho \"Hello $NAME\"\n\nfor file in *.md; do\n    echo \"Processing $file\"\ndone\n\nwhile read line; do\n    echo \"$line\"\ndone < input.txt\n```\n\n## Functions\n\n```bash\ngreet() {\n    local name=$1\n    echo \"Hello, $name!\"\n}\ngreet \"Alice\"\n```\n",
]

DB_CONTENTS = [
    "# SQL Basics\n\n## SELECT queries\n\n```sql\nSELECT * FROM users WHERE age > 18;\nSELECT name, COUNT(*) FROM orders GROUP BY name;\nSELECT * FROM users ORDER BY created_at DESC LIMIT 10;\n```\n\n## JOINs\n\n```sql\nSELECT u.name, o.total\nFROM users u\nJOIN orders o ON u.id = o.user_id\nWHERE o.total > 100;\n```\n\n## Indexes\n\n```sql\nCREATE INDEX idx_users_email ON users(email);\nCREATE INDEX idx_orders_date ON orders(created_at);\n```\n",
    "# Database Design\n\n## Normalization\n\n- **1NF**: Atomic values, no repeating groups\n- **2NF**: 1NF + no partial dependencies\n- **3NF**: 2NF + no transitive dependencies\n\n## Schema Design Example\n\n```sql\nCREATE TABLE users (\n    id INTEGER PRIMARY KEY,\n    email TEXT UNIQUE NOT NULL,\n    name TEXT NOT NULL,\n    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n);\n\nCREATE TABLE posts (\n    id INTEGER PRIMARY KEY,\n    user_id INTEGER REFERENCES users(id),\n    title TEXT NOT NULL,\n    content TEXT,\n    published BOOLEAN DEFAULT FALSE\n);\n```\n\n## Performance Tips\n\n- Add indexes on frequently queried columns\n- Use EXPLAIN QUERY PLAN to check query performance\n- Denormalize only when performance demands it\n",
]

API_CONTENTS = [
    "# REST API Design\n\n## HTTP Methods\n\n- `GET` — retrieve resources\n- `POST` — create resources\n- `PUT` — replace resources\n- `PATCH` — partial update\n- `DELETE` — remove resources\n\n## Status Codes\n\n- `200` OK\n- `201` Created\n- `400` Bad Request\n- `401` Unauthorized\n- `404` Not Found\n- `500` Internal Server Error\n\n## Example Endpoints\n\n```\nGET    /api/users\nGET    /api/users/:id\nPOST   /api/users\nPUT    /api/users/:id\nDELETE /api/users/:id\n```\n",
    "# API Authentication\n\n## JWT Tokens\n\n```json\n{\n    \"header\": {\"alg\": \"HS256\", \"typ\": \"JWT\"},\n    \"payload\": {\"sub\": \"1234567890\", \"name\": \"John\"},\n    \"signature\": \"HMACSHA256(base64(header) + base64(payload), secret)\"\n}\n```\n\n## OAuth 2.0 Flow\n\n1. Client requests authorization\n2. User grants permission\n3. Client receives authorization code\n4. Client exchanges code for access token\n5. Client uses token to access resources\n\n## API Keys\n\nSimple but less secure than OAuth. Pass in header:\n```\nAuthorization: Bearer your-api-key-here\n```\n",
]

ML_CONTENTS = [
    "# Machine Learning Basics\n\n## Supervised Learning\n\n- **Classification**: predict category (spam/not spam)\n- **Regression**: predict continuous value (house price)\n\n## Model Training Pipeline\n\n1. Collect and clean data\n2. Feature engineering\n3. Split into train/test sets\n4. Train model\n5. Evaluate metrics\n6. Hyperparameter tuning\n7. Deploy\n\n## Common Algorithms\n\n| Algorithm | Type | Use Case |\n|-----------|------|----------|\n| Linear Regression | Regression | Price prediction |\n| Random Forest | Both | General purpose |\n| SVM | Classification | Text classification |\n| Neural Networks | Both | Complex patterns |\n",
    "# Deep Learning Notes\n\n## Neural Network Architecture\n\n```\nInput Layer → Hidden Layers → Output Layer\n```\n\n## Activation Functions\n\n- **ReLU**: f(x) = max(0, x)\n- **Sigmoid**: f(x) = 1/(1+e^-x)\n- **Tanh**: f(x) = (e^x - e^-x)/(e^x + e^-x)\n- **Softmax**: for multi-class classification output\n\n## PyTorch Example\n\n```python\nimport torch\nimport torch.nn as nn\n\nclass SimpleNet(nn.Module):\n    def __init__(self):\n        super().__init__()\n        self.fc1 = nn.Linear(784, 128)\n        self.fc2 = nn.Linear(128, 10)\n\n    def forward(self, x):\n        x = torch.relu(self.fc1(x))\n        x = self.fc2(x)\n        return x\n```\n",
]

CLOUD_CONTENTS = [
    "# Cloud Computing\n\n## AWS Services\n\n- **EC2**: Virtual servers\n- **S3**: Object storage\n- **Lambda**: Serverless functions\n- **RDS**: Managed databases\n- **ECS/EKS**: Container orchestration\n\n## Cost Optimization\n\n1. Use Reserved Instances for predictable workloads\n2. Auto-scaling to match demand\n3. S3 lifecycle policies\n4. Right-size instances\n5. Use Spot Instances for fault-tolerant workloads\n",
    "# Serverless Architecture\n\n## Benefits\n\n- No server management\n- Auto-scaling\n- Pay per invocation\n- High availability built-in\n\n## AWS Lambda Example\n\n```python\ndef handler(event, context):\n    name = event.get('name', 'World')\n    return {\n        'statusCode': 200,\n        'body': f'Hello {name}!'\n    }\n```\n\n## Cold Starts\n\nLambda functions experience cold starts when:\n- First invocation\n- After period of inactivity\n- After deployment\n\nMitigate with provisioned concurrency or keeping functions warm.\n",
]

SECURITY_CONTENTS = [
    "# Cybersecurity Notes\n\n## OWASP Top 10\n\n1. Injection (SQL, NoSQL, OS)\n2. Broken Authentication\n3. Sensitive Data Exposure\n4. XML External Entities (XXE)\n5. Broken Access Control\n6. Security Misconfiguration\n7. Cross-Site Scripting (XSS)\n8. Insecure Deserialization\n9. Using Components with Known Vulnerabilities\n10. Insufficient Logging\n\n## Security Best Practices\n\n- Input validation and sanitization\n- Parameterized queries (prevent SQL injection)\n- HTTPS everywhere\n- Content Security Policy headers\n- Regular dependency updates\n- Principle of least privilege\n",
    "# Encryption and Hashing\n\n## Symmetric Encryption\n\n- AES-256 for data at rest\n- Same key for encrypt/decrypt\n\n## Asymmetric Encryption\n\n- RSA, ECDSA\n- Public key to encrypt, private key to decrypt\n- Used in TLS/SSL\n\n## Hashing\n\n```python\nimport hashlib\n# Password hashing (use bcrypt in production)\nhash = hashlib.sha256(password.encode()).hexdigest()\n```\n\n## Best Practices\n\n- Never store plaintext passwords\n- Use bcrypt/argon2 for password hashing\n- Use strong random salts\n- Rotate keys regularly\n",
]

DEVOPS_CONTENTS = [
    "# DevOps Practices\n\n## CI/CD Pipeline\n\n1. **Code** → commit to repository\n2. **Build** → compile and package\n3. **Test** → automated testing\n4. **Deploy** → staging/production\n5. **Monitor** → observe and alert\n\n## Tools\n\n- **Jenkins**: Traditional CI server\n- **GitHub Actions**: Cloud-native CI/CD\n- **GitLab CI**: Integrated with GitLab\n- **ArgoCD**: GitOps for Kubernetes\n\n## Infrastructure as Code\n\n```hcl\n# Terraform example\nresource \"aws_instance\" \"web\" {\n    ami           = \"ami-12345678\"\n    instance_type = \"t2.micro\"\n\n    tags = {\n        Name = \"web-server\"\n    }\n}\n```\n",
    "# Monitoring and Observability\n\n## Three Pillars\n\n1. **Metrics**: CPU, memory, request rate, error rate\n2. **Logs**: Application and system logs\n3. **Traces**: Distributed request tracking\n\n## Tools\n\n- **Prometheus**: Metrics collection and alerting\n- **Grafana**: Visualization dashboards\n- **ELK Stack**: Elasticsearch + Logstash + Kibana\n- **Jaeger**: Distributed tracing\n\n## Key Metrics\n\n- Request latency (p50, p95, p99)\n- Error rate (5xx responses)\n- Saturation (CPU, memory, disk usage)\n- Throughput (requests per second)\n",
]

K8S_CONTENTS = [
    "# Kubernetes Notes\n\n## Core Concepts\n\n- **Pod**: Smallest deployable unit\n- **Service**: Stable network endpoint\n- **Deployment**: Manages pod replicas\n- **ConfigMap/Secret**: Configuration data\n- **Ingress**: External HTTP routing\n\n## kubectl Commands\n\n```bash\nkubectl get pods\nkubectl describe pod my-pod\nkubectl logs my-pod\nkubectl exec -it my-pod -- /bin/sh\nkubectl apply -f deployment.yaml\nkubectl rollout status deployment/my-app\n```\n\n## Deployment Example\n\n```yaml\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: web-app\nspec:\n  replicas: 3\n  selector:\n    matchLabels:\n      app: web\n  template:\n    metadata:\n      labels:\n        app: web\n    spec:\n      containers:\n      - name: web\n        image: nginx:latest\n        ports:\n        - containerPort: 80\n```\n",
]

RUST_CONTENTS = [
    "# Rust Programming\n\n## Ownership and Borrowing\n\n```rust\nfn main() {\n    let s1 = String::from(\"hello\");\n    let s2 = s1;  // s1 is moved to s2\n    // println!(\"{}\", s1);  // Error: s1 no longer valid\n\n    let s3 = String::from(\"world\");\n    let len = calculate_length(&s3);  // borrow\n    println!(\"{} is {} chars\", s3, len);  // s3 still valid\n}\n\nfn calculate_length(s: &String) -> usize {\n    s.len()\n}\n```\n\n## Pattern Matching\n\n```rust\nmatch value {\n    1 => println!(\"one\"),\n    2 | 3 => println!(\"two or three\"),\n    4..=10 => println!(\"four to ten\"),\n    _ => println!(\"other\"),\n}\n```\n\n## Error Handling\n\n```rust\nfn divide(a: f64, b: f64) -> Result<f64, String> {\n    if b == 0.0 {\n        Err(String::from(\"division by zero\"))\n    } else {\n        Ok(a / b)\n    }\n}\n```\n",
]

GO_CONTENTS = [
    "# Go Programming\n\n## Goroutines and Channels\n\n```go\nfunc main() {\n    ch := make(chan string)\n\n    go func() {\n        ch <- \"hello from goroutine\"\n    }()\n\n    msg := <-ch\n    fmt.Println(msg)\n}\n```\n\n## Error Handling\n\n```go\nfunc divide(a, b float64) (float64, error) {\n    if b == 0 {\n        return 0, fmt.Errorf(\"division by zero\")\n    }\n    return a / b, nil\n}\n\nresult, err := divide(10, 0)\nif err != nil {\n    log.Fatal(err)\n}\n```\n\n## Structs and Interfaces\n\n```go\ntype Shape interface {\n    Area() float64\n}\n\ntype Circle struct {\n    Radius float64\n}\n\nfunc (c Circle) Area() float64 {\n    return math.Pi * c.Radius * c.Radius\n}\n```\n",
    "# Go Web Server\n\n## net/http\n\n```go\npackage main\n\nimport (\n    \"fmt\"\n    \"net/http\"\n)\n\nfunc handler(w http.ResponseWriter, r *http.Request) {\n    fmt.Fprintf(w, \"Hello, %s!\", r.URL.Path[1:])\n}\n\nfunc main() {\n    http.HandleFunc(\"/\", handler)\n    http.ListenAndServe(\":8080\", nil)\n}\n```\n\n## Gin Framework\n\n```go\nrouter := gin.Default()\nrouter.GET(\"/users/:id\", func(c *gin.Context) {\n    id := c.Param(\"id\")\n    c.JSON(200, gin.H{\"id\": id})\n})\nrouter.Run(\":8080\")\n```\n",
]

MISC_CONTENTS = [
    "# Meeting Notes 2024-01-15\n\n## Attendees\n- Alice, Bob, Charlie\n\n## Agenda\n1. Sprint review\n2. Backlog grooming\n3. Architecture discussion\n\n## Action Items\n- [ ] Alice: Update API documentation by Friday\n- [ ] Bob: Fix authentication bug #234\n- [ ] Charlie: Research caching solutions\n\n## Decisions\n- Adopt Redis for session caching\n- Move to microservices architecture in Q2\n- Weekly code review sessions on Thursdays\n",
    "# Book Notes: Clean Code\n\n## Key Principles\n\n1. **Meaningful Names**: Variables and functions should reveal intent\n2. **Functions**: Small, do one thing, descriptive names\n3. **Comments**: Code should be self-documenting; comments explain *why*\n4. **Error Handling**: Use exceptions, don't return error codes\n5. **Testing**: TDD — write tests first\n\n## Quotes\n\n> \"The ratio of time spent reading versus writing is well over 10 to 1.\"\n\n> \"Indeed, the ratio of time spent reading versus writing is well over 10 to 1. We are constantly reading old code as part of the effort to write new code.\"\n\n## Anti-patterns\n\n- Magic numbers\n- Dead code\n- God classes\n- Feature envy\n- Long parameter lists\n",
    "# Project Ideas\n\n## Web Apps\n- Personal finance tracker\n- Recipe management system\n- Habit tracker with streaks\n- Bookmark manager with tags\n\n## CLI Tools\n- File organizer by type/date\n- Git repo status aggregator\n- Markdown to PDF converter\n- Dependency update checker\n\n## Learning Projects\n- Build a mini database from scratch\n- Implement a simple compiler\n- Create a chat application with WebSockets\n- Write a key-value store in Rust\n",
    "# Networking Basics\n\n## OSI Model\n\n| Layer | Name | Protocol Examples |\n|-------|------|-------------------|\n| 7 | Application | HTTP, FTP, SMTP |\n| 6 | Presentation | SSL/TLS |\n| 5 | Session | NetBIOS |\n| 4 | Transport | TCP, UDP |\n| 3 | Network | IP, ICMP |\n| 2 | Data Link | Ethernet, WiFi |\n| 1 | Physical | Cables, signals |\n\n## TCP vs UDP\n\n- **TCP**: Reliable, ordered, connection-oriented\n- **UDP**: Fast, unreliable, connectionless\n\n## DNS Resolution\n\n1. Check local cache\n2. Query recursive resolver\n3. Root → TLD → Authoritative nameserver\n4. Return IP address\n",
    "# Data Structures\n\n## Arrays vs Linked Lists\n\n| Operation | Array | Linked List |\n|-----------|-------|-------------|\n| Access | O(1) | O(n) |\n| Insert head | O(n) | O(1) |\n| Insert tail | O(1)* | O(1) |\n| Search | O(n) | O(n) |\n\n## Hash Tables\n\n- Average O(1) lookup, insert, delete\n- Collisions handled by chaining or open addressing\n- Load factor > 0.75 triggers resize\n\n## Trees\n\n- **BST**: O(log n) operations when balanced\n- **AVL/Red-Black**: Self-balancing BSTs\n- **B-Tree**: Used in databases and filesystems\n- **Trie**: Efficient for prefix searches\n",
    "# Algorithm Patterns\n\n## Sliding Window\n\n```python\ndef max_sum_subarray(arr, k):\n    window_sum = sum(arr[:k])\n    max_sum = window_sum\n    for i in range(k, len(arr)):\n        window_sum += arr[i] - arr[i-k]\n        max_sum = max(max_sum, window_sum)\n    return max_sum\n```\n\n## Two Pointers\n\n```python\ndef two_sum_sorted(arr, target):\n    left, right = 0, len(arr) - 1\n    while left < right:\n        s = arr[left] + arr[right]\n        if s == target:\n            return [left, right]\n        elif s < target:\n            left += 1\n        else:\n            right -= 1\n```\n\n## BFS/DFS\n\n- **BFS**: Queue, finds shortest path in unweighted graph\n- **DFS**: Stack/recursion, explores deep first\n",
]

# Map topics to content pools
CONTENT_MAP = {
    "Python Programming": PYTHON_CONTENTS,
    "JavaScript Development": JS_CONTENTS,
    "Docker Containers": DOCKER_CONTENTS,
    "Git Version Control": GIT_CONTENTS,
    "Linux Commands": LINUX_CONTENTS,
    "Database Design": DB_CONTENTS,
    "REST API Design": API_CONTENTS,
    "Machine Learning": ML_CONTENTS,
    "Cloud Computing": CLOUD_CONTENTS,
    "Cybersecurity": SECURITY_CONTENTS,
    "DevOps Practices": DEVOPS_CONTENTS,
    "Kubernetes Orchestration": K8S_CONTENTS,
    "Rust Language": RUST_CONTENTS,
    "Go Programming": GO_CONTENTS,
    "TypeScript Tips": JS_CONTENTS,
    "React Framework": JS_CONTENTS,
    "Data Structures": MISC_CONTENTS,
    "Algorithm Notes": MISC_CONTENTS,
    "Networking Basics": MISC_CONTENTS,
    "Project Management": MISC_CONTENTS,
}

SUBFOLDERS = [
    "programming",
    "devops",
    "notes",
    "learning",
    "work",
    "reference",
    "tutorials",
    "cheatsheets",
]


def generate_notes(count: int = 200) -> None:
    """Generate sample markdown notes."""
    SAMPLE_NOTES_DIR.mkdir(exist_ok=True)

    # Also create subfolders
    for sub in SUBFOLDERS:
        (SAMPLE_NOTES_DIR / sub).mkdir(exist_ok=True)

    files_created = 0

    for i in range(count):
        topic = random.choice(TOPICS)
        contents_pool = CONTENT_MAP.get(topic, MISC_CONTENTS)
        content = random.choice(contents_pool)

        # Decide if file goes in a subfolder
        if random.random() < 0.6:
            subfolder = random.choice(SUBFOLDERS)
            filename = f"{subfolder}/{topic.lower().replace(' ', '-')}_{i+1:03d}.md"
        else:
            filename = f"{topic.lower().replace(' ', '-')}_{i+1:03d}.md"

        # Sometimes add extra random content
        if random.random() < 0.3:
            extra_topic = random.choice(TOPICS)
            extra_pool = CONTENT_MAP.get(extra_topic, MISC_CONTENTS)
            extra = random.choice(extra_pool)
            content += f"\n\n---\n\n## Related: {extra_topic}\n\n" + extra[:200]

        filepath = SAMPLE_NOTES_DIR / filename
        filepath.parent.mkdir(parents=True, exist_ok=True)
        filepath.write_text(content, encoding="utf-8")
        files_created += 1

    print(f"Generated {files_created} sample markdown notes in {SAMPLE_NOTES_DIR}")


if __name__ == "__main__":
    random.seed(42)  # Reproducible
    generate_notes(200)
