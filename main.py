print("------ demo functions----")
def print_multiplication_table(num):
    print(f"Multiplication Table for {num}:")
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")
    print()

def ham_bac_nhat(a, b):
    if a == 0:
        if b == 0:
            print("Phuong trinh co vo so nghiem")
        else:
            print("Phuong trinh vo nghiem")
    else:
        x = -b / a
        print(f"Phuong trinh co nghiem x = {x}")

def ham_bac_hai(a, b, c):
    if a == 0:
        ham_bac_nhat(b, c)
    else:
        delta = b**2 - 4*a*c
        if delta < 0:
            print("Phuong trinh vo nghiem")
        elif delta == 0:
            x = -b / (2*a)
            print(f"Phuong trinh co nghiem kep x = {x}")
        else:
            x1 = (-b + delta**0.5) / (2*a)
            x2 = (-b - delta**0.5) / (2*a)
            print(f"Phuong trinh co 2 nghiem phan biet: x1 = {x1}, x2 = {x2}")

def so_chinh_phuong(n):
    if n < 0:
        return False
    root = int(n**0.5)
    return root * root == n


def main():
    num = int(input("Enter a number to print its multiplication table: "))
    print_multiplication_table(num)

    n = int(input("Enter a number to check if it's a perfect square: "))
    if so_chinh_phuong(n):
        print(f"{n} is a perfect square.")
    else:
        print(f"{n} is not a perfect square.")

    a = float(input("Nhap a: "))
    b = float(input("Nhap b: "))
    c = float(input("Nhap c: "))
    ham_bac_hai(a, b, c)

    print("This is the main function.")




if __name__ == "__main__":
    main()