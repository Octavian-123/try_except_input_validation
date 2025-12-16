
vrfy = False

while (not vrfy):
    try:
        age = int(input("Enter age: "))

        if 0 <= age <= 120:

            if age >= 18:

                print("Adult")
                vrfy = True
                
            else:
                print("Minor")
                vrfy = True
                
        else:
            print("\nError: age must be 0-120")

    except ValueError:

        print("\nError: Please enter a number")

