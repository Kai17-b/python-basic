a = int(input("enter the data: "))
match a:
    case 2:
        print("monday")
    case 3:
        print("tuesday")
    case 4:
        print("wednesday")
    case 5:
        print("thursday")
    case 6:
        print("friday")
    case 7:
        print("saturday")
    case 1:
        print("sunday")
    case _:
        print("invalid data")
    