file_name = "Groceries.txt"

with open(file_name, "w") as file:
    file.write("Apples\n")
    file.write("Bread\n")
    file.write("Milk\n")

print("=== INITIAL SHOPPING LIST ===")
with open(file_name, "r") as file:
    print(file.read())

item_to_add = input("Enter an item to append to the shopping list: ")
with open(file_name, "a") as file:
    file.write(item_to_add + "\n")

print("\n=== UPDATED SHOPPING LIST (LINE BY LINE) ===")
with open(file_name, "r") as file:
    line_number = 1
    for line in file:
        print(f"{line_number}. {line.strip()}")
        line_number += 1