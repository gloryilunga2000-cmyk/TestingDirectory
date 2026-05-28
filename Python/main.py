
# with open("database.txt", "r") as file:
#     read_file = file.read()
#     print("Currently the file contains this info...", len(read_file))

srcFile = "database.txt"


def record_new_book():
        book_id = input("Enter your book ID here:... ")
        title = input("Enter your book title here:... ")
        author = input("Enter book author:... ")
        category = input("Enter book category:... ")
        available_copies = input("Enter number of copies:... ")
        book_recorded = str([book_id, title, author, category, available_copies])
        with open(srcFile, "a") as file:
            file.write(book_recorded)
            print("Book Successfully recorded")
            homes_screen()


def exit_program ():
    exit_option = input("Please type `exit` to close program.")
    if exit_option == "exit":
        print("Goodbye!")
        exit()

def age_validation (Age):
    if int(Age) > 18:
        print("You are an adult. Enjoy the program.")
        return homes_screen()
    else:
        int(Age) < 18 
        print("You are to young to use program")
        print(exit_program())


def homes_screen():
    print("Hi, welcome to your program")
    print("Option Menu")
    print("1. Start")
    print("2. Record New book")
    print("3. Exit")
    option_selection = input("Please select option. `(Exampe: Type 1 for Home.)`")

    if option_selection == "1":
        User = input("What is your name? ")
        Age = input("What is your age? ")
        print("Hallo ", User, "😁")
        print(age_validation())

    if option_selection == "2":
        record_new_book()
  
    if option_selection == "3":
        exit_program()



print(homes_screen())






