from schedule import Schedule


def bst_demo():

    print("\nLOADING BST SCHEDULE...\n")

    bst_schedule = Schedule(use_avl=False)

    bst_schedule.load_csv("courses_2023.csv")

    print("BST HEIGHT:")
    print(bst_schedule.height())

    return bst_schedule


def avl_demo():

    print("\nLOADING AVL SCHEDULE...\n")

    avl_schedule = Schedule(use_avl=True)

    avl_schedule.load_csv("courses_2023.csv")

    print("AVL HEIGHT:")
    print(avl_schedule.height())

    return avl_schedule


def menu():

    bst_schedule = bst_demo()
    avl_schedule = avl_demo()

    while True:

        print("\n===== COURSE SCHEDULE MENU =====")
        print("1. Display All Courses")
        print("2. Search by Subject")
        print("3. Search by Catalog")
        print("4. Search by Instructor")
        print("5. Display BST Height")
        print("6. Display AVL Height")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            print("\nBST COURSES:\n")
            bst_schedule.display_all()

        elif choice == "2":

            subject = input("Enter subject: ")
            bst_schedule.search_subject(subject)

        elif choice == "3":

            catalog = input("Enter catalog: ")
            bst_schedule.search_catalog(catalog)

        elif choice == "4":

            instructor = input("Enter instructor: ")
            bst_schedule.search_instructor(instructor)

        elif choice == "5":

            print("\nBST HEIGHT:")
            print(bst_schedule.height())

        elif choice == "6":

            print("\nAVL HEIGHT:")
            print(avl_schedule.height())

        elif choice == "7":

            print("Goodbye.")
            break

        else:
            print("Invalid choice.")


menu()
