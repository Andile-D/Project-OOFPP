"""
This file will be a user guide
storing the file to json
"""

# Option 1
import json

with open("testing.py", "r") as json_file:
    app = json_file.read()
    print(app)
data = json.loads(app)
