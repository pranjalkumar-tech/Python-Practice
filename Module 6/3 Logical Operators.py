# AND (and)
age = 20
has_id = True

if age >= 18 and has_id == True:
    print("Entry allowed")
else:
    print("Entry denied")

# OR (or)
day = "Sunday"

if day == "Saturday" or day == "Sunday":
    print("It is a weekend")
else:
    print("It is a weekday")

# NOT (not)
is_raining = False

if not is_raining:
    print("You can go outside")
else:
    print("Take an umbrella")