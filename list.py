Gaylist = ["phuc", "bao", "khoi", "ngon"]
length = len(Gaylist)
print("length of list:", length)

print("first_gay =", Gaylist[0])
print("last_gay =", Gaylist[-1])
print("Gaylist[1:3]:", Gaylist[1:3]) #SO ben phai dau hai cham kh bao gio duoc lay

if "Khang" in Gaylist:
    print("Khang is in the Gaylist")
else:
    print("Khang is too powerful")

Gaylist[0] = "Thinh"
print(Gaylist)

Gaylist.append("ti")
Gaylist.insert(3, "minh")
print(Gaylist)

Gaylist.sort()
print(Gaylist)

Gaylist.remove("ti")
print(Gaylist)

del Gaylist[0]
print(Gaylist)

Gaylist.clear
print(Gaylist)