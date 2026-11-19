print("--------------- Demo the Loop-----------")

myAnimal = ["dog", "cat", "bird", "fish"]

for animal in myAnimal:
    print(animal)


print("--------------- Demo the Loop with Count-----------")
myNumbers = [1, 2, 3, 4, 5]
print("list of numbers: ", myNumbers)
count = 0
for number in myNumbers:
    if number % 2 == 0:
        count += 1
    print(number)
print(f"Count of even numbers: {count}")