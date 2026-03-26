def write_file():
    data = input("Enter data to write: ")
    with open("data.txt", "w") as f:
        f.write(data + "\n")
    print("Data written successfully!")

def read_file():
    try:
        with open("data.txt", "r") as f:
            print("File Content:")
            print(f.read())
    except FileNotFoundError:
        print("File does not exist!")

def append_file():
    data = input("Enter data to append: ")
    with open("data.txt", "a") as f:
        f.write(data + "\n")
    print("Data appended successfully!")

while True:
    print("--- File Integration Menu ---")
    print("1. Write to file")
    print("2. Read file")
    print("3. Append to file")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        write_file()
    elif choice == "2":
        read_file()
    elif choice == "3":
        append_file()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice!")
