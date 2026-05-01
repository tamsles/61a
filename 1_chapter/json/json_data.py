import json

data = [
    {"name": "Gerald",
    "age": 18,
    "is_student": True,
    "hobbies": ["reading", "swimming", "gaming"],
    "address": {
        "street": "123 Main St",
        "city": "New York",
        "state": "NY",
        "zip": "10001"}
    },
    {"name": "Mike",
    "age": 19,
    "is_student": False,
    "hobbies": ["swimming", "gaming"],
    "address": {
        "street": "456 Main St",
        "city": "Los Angeles",
        "state": "CA",
        "zip": "90001"
    }
    }
]

data_j_str = json.dumps(data)

d = {"name": "Gerald", "addr" : "123 Main St"}
d_j_str = json.dumps(d)

print(f"{data_j_str}, {d_j_str}")

das = json.loads(data_j_str)
print(das)