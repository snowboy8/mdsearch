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

## Related: Networking Basics

# Project Ideas

## Web Apps
- Personal finance tracker
- Recipe management system
- Habit tracker with streaks
- Bookmark manager with tags

## CLI Tools
- File organizer by type/date
- Git repo stat