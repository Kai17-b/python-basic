def main():
    print("---Demo Try Except---")
    try:
        input_number = int(input("enter a number: "))
        result = 10 / input_number
        print(f"Result: {result:.2f}")

    except ValueError as e:
        print(f"Error: Please enter an integer number!")
    
    except ZeroDivisionError as e:
        print(f"Error: {e}")

    except Exception as e:
        print(f"Error: {e}")

    else:
        print("No error occurred")
    finally:
        print("Finally block executed")

if __name__ == "__main__":
    main()