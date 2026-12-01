# Accessing keys and values
d = {"a": 10, "b": 20}

print(d.keys())  # returns keys
print(d.values())  # returns values
print(d.items())  # returns key-value pairs
print(d.get("a"))  # returns value of key "a"


# Adding and updating elements
d = {"a": 10, "b": 20}

d.update({"b": 50, "c": 30})
print(d)  # {'a': 10, 'b': 50, 'c': 30}


# Removing elements
d = {"a": 10, "b": 20, "c": 30}

d.pop("a")
print(d)  # {'b': 20, 'c': 30}

d.popitem()
print(d)  # {'b': 20} (Removes last pair)

d.clear()
print(d)  # {}