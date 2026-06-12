# jdb.py
Python implementation of JDB

## Usage

```py
import jdb

db = jdb.load('./index.jdb')

for entry in db:
  print(f"{entry = }")
```