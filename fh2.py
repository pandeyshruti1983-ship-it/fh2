with open("sample.txt")as file:
    print(file.read(5))
    print(file.tell())
    print(file.read(5))
    print(file.tell())

with open("sample.txt", "r")as file:
    print(file.read(10))

with open("sample", "r")as file:
    line = file.readline()
    print(line)

with open("sample.txt", "r")as file:
    print(file.readline())
    print(file.readline())
    print(file.readline())

with open("sample.txt", "r")as file:
    lines = file.readlines()
    print(lines)







with open("sample.txt", "r")as file:
    for line in file:
         print(line)

with open("sample.txt", "r")as file:
    for line in file.readlines():
        print(line.strip())




with open("sample.txt", "r")as file:
    print("Reading  only part of the line (10 characters):")
    print(file.read(10))

with open("sample.txt", "r")as file:
    print("\nreading one single line")
    print(file.readline())

with open("sample.txt", "r")as file:
    print("\n reading first three lines")
    print(file.readline())
    print(file.readline())
    print(file.readline())

with open("sample.txt", "r")as file:
    print("\nreading all the lines as list")
    print(file.readline())



with open("sample.txt", "r")as file:
    print("\n looping through file lines")
    for line in file:
        print(line.strip())
