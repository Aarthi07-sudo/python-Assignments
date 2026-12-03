filename = input("Enter file name: ")

try:
    with open(filename, "r") as file:
        text = file.read()

    words = text.split()
    lines = text.splitlines()
    characters = len(text)

    print("\n--- WORD COUNTER ---")
    print("Number of Words:", len(words))
    print("Number of Lines:", len(lines))
    print("Number of Characters:", characters)

except FileNotFoundError:
    print("File not found!")