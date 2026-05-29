# Python Data Science

Using pandas and numpy for data analysis:

```python
import pandas as pd
import numpy as np

df = pd.read_csv('data.csv')
df.describe()
```

## Visualization with matplotlib

```python
import matplotlib.pyplot as plt
plt.plot(df['x'], df['y'])
plt.show()
```

## Machine Learning with scikit-learn

```python
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
```
