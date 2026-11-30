Name = input("Enter your name: ")
Date = input("Enter the date (DD/MM/YYYY): ")

Text = '''Dear <Name>,
You are selected!
<Date>'''

print(Text.replace("<Name>", Name).replace("<Date>", Date))