contacts = ["Alice", "Bob", "Charlie", "David", "Eve"]
print(contacts)

name = input("who are you looking for? ")

for i in contacts:
    if i == name:
        print("found")
        break
else:
    print("contact not found")

found = False
for i in contacts:
    if i == name:
        found = True
        break

if found:
    print("Found", name, "at  index", contacts.index(name))
else:
    print("contact not found")

