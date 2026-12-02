s = set()

s.add(20)    # {20}
s.add(20.0)  # {20}
s.add("20")  # {20, "20"}

print(s)
print(len(s))  # 2