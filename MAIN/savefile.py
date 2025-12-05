try:
    with open("names.txt", "w") as file:
        file.write("Alice\nBob\nCharlie\n")
except Exception as e:
    print(f"An error occurred: {e}")