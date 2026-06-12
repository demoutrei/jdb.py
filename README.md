# jdb.py
Python implementation of [13eckdev's JDB Specification](<https://codeberg.org/13eckdev/jdb-spec/src/branch/main>)

## Usage

```py
import jdb

db = jdb.load('./index.jdb')

for entry in db:
  print(f"{entry = }")
```