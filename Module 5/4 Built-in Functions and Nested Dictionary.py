# Built-in Dictionary Functions
d = {"a": 10, "c": 30, "b": 20,}

print(len(d))          # 3
print(max(d))          # c
print(min(d))          # a
print(sum(d.values())) # 60
print(sorted(d))       # ['a', 'b', 'c']


# Nested Dictionary
students = {
    "student1": {"name": "Rahul", "age": 20},
    "student2": {"name": "Aman", "age": 21}
}

print(students["student1"])  # {'name': 'Rahul', 'age': 20}
print(students["student1"]["name"])  # Rahul
print(students["student2"]["age"])  # 21