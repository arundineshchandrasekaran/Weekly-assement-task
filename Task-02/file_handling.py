
import csv
import json

# Step 1: Read employee data from CSV file
employees = []

with open("employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    # Display CSV column names
    print("CSV Headers:", reader.fieldnames)

    for row in reader:
        # Display each employee record
        print(row)

        # Convert salary into integer
        row["salary"] = int(row["salary"])

        employees.append(row)


# Step 2: Write employee data into JSON file
with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)


# Step 3: Find employees earning above 50000
high_earners = []

for employee in employees:
    if employee["salary"] > 50000:
        high_earners.append(employee)


# Step 4: Write high earners into CSV file
with open("high_earners.csv", "w", newline="") as file:

    fieldnames = ["id", "name", "department", "salary", "city"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(high_earners)


# Step 5: Display results
print("\nRows read:", len(employees))
print("High earners:", len(high_earners))

print("Files created successfully!")
