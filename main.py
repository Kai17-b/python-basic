import os

def main():
    print("Demo File Example")
    #To open file, use open() function
    print("Opening the file...")
    print("using open() function...")
    my_file = open("demo.txt", "r") # "r" stands fot read
    print(my_file.read()) # read() method reads the entire file content
    my_file.close()
    print("Closing the file...")

    print("using with statement...")
    with open("demo.txt", "r") as my_new_file:
        content = my_new_file.read()
        print(content)

    print("using for to read each line...")
    with open("demo.txt", "r") as my_new_file:
        line = my_new_file.readline()
        print(line)
        line = my_new_file.readline()
        print(line)

    print("using readline() to return one line")
    with open("demo.txt", "r") as my_new_file:
        line = my_new_file.readline()
        print(line)
        line = my_new_file.readline()
        print(line)
    print(line)

    print("append an existed file...........")
    with open("demo.txt", "a") as my_new_file:  # "a" stands for append
        my_new_file.write("My new content, this is a my new line.")
    print("read appended an existed")
    with open("demo.txt", "r") as my_new_file:
        content = my_new_file.read()
        print(content)

    print("writing an existed file...........")
    with open("demo.txt", "w") as my_new_file:  # "w" stands for write
        my_new_file.write("My new content, this is a new line.")

    print("reading an existed file")
    with open("demo.txt", "r") as my_new_file:
        content = my_new_file.read()
        print(content)

    # check a file exist
    if os.path.exists("demo.txt"):
        print("demo.txt exists")
    else:
        print("demo.txt does not exist")
    
if __name__ == "__main__":
    main()