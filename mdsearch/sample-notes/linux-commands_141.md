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
done < input.txt
```

## Functions

```bash
greet() {
    local name=$1
    echo "Hello, $name!"
}
greet "Alice"
```


---

## Related: Database Design

# Database Design

## Normalization

- **1NF**: Atomic values, no repeating groups
- **2NF**: 1NF + no partial dependencies
- **3NF**: 2NF + no transitive dependencies

## Schema Design Example

```sq