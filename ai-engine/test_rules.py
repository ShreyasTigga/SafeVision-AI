from rules.ppe_rules import is_helmet_associated

person = (100, 50, 300, 450)

helmet1 = (150, 55, 250, 100)

helmet2 = (350, 100, 450, 150)

helmet3 = (150, 300, 230, 350)

print("Helmet 1:", is_helmet_associated(person, helmet1))

print("Helmet 2:", is_helmet_associated(person, helmet2))

print("Helmet 3:", is_helmet_associated(person, helmet3))