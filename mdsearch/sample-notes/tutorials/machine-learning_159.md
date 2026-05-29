# Deep Learning Notes

## Neural Network Architecture

```
Input Layer → Hidden Layers → Output Layer
```

## Activation Functions

- **ReLU**: f(x) = max(0, x)
- **Sigmoid**: f(x) = 1/(1+e^-x)
- **Tanh**: f(x) = (e^x - e^-x)/(e^x + e^-x)
- **Softmax**: for multi-class classification output

## PyTorch Example

```python
import torch
import torch.nn as nn

class SimpleNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(784, 128)
        self.fc2 = nn.Linear(128, 10)

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = self.fc2(x)
        return x
```


---

## Related: Project Management

# Data Structures

## Arrays vs Linked Lists

| Operation | Array | Linked List |
|-----------|-------|-------------|
| Access | O(1) | O(n) |
| Insert head | O(n) | O(1) |
| Insert tail | O(1)* | O(1