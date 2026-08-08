A = 0
B = 0


def standard_dialogue():
    print("\nOfficer: Thank you for speaking with us.")


def Ask_A():
    print("Officer: Question A")


def Ask_B():
    print("Officer: Question B")


def A_answer():
    print("Rachel: Answer A")


def B_answer():
    print("Rachel: Answer B")


def End_verdict():
    print("\nWhat is your decision?")
    print("A - Guilty")
    print("B - Not Guilty")
    return input("Choice: ").upper()


def loop():
    global A, B

    while True:

        standard_dialogue()

        print("\nChoose an option:")
        print("A - Ask Question A")
        print("B - Ask Question B")
        print("END - Finish Interview")

        answer = input("Choice: ").upper()

        if answer == "A":
            Ask_A()
            A += 1
            A_answer()

        elif answer == "B":
            Ask_B()
            B += 1
            B_answer()

        elif answer == "END":
            break

        else:
            print("Invalid option.")

    verdict = End_verdict()

    if verdict == "A":
        print("You decided Rachel is GUILTY.")

    elif verdict == "B":
        print("You decided Rachel is NOT GUILTY.")

    else:
        print("Invalid verdict.")

    print(f"\nQuestions asked:")
    print(f"A questions: {A}")
    print(f"B questions: {B}")


loop()