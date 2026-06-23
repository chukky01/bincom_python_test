
import time

from q1_display_polling_unit_results import display_question1
from q2_sum_lga_results import display_question2
from q3_add_new_polling_unit_results import display_question3

def main():
    #main function
    while True:
        print()
        print("BINCOM PYTHON INTERVIEW TEST")
        print()
        time.sleep(1)

        print("\nPlease select an option:")
        print()
        time.sleep(1)

        print("1) View Polling Unit Results (Question 1)")
        print()
        time.sleep(1)

        print("2) View Total LGA Results (Question 2)")
        print()
        time.sleep(1)

        print("3) Add New Polling Unit Results (Question 3)")
        print()
        time.sleep(1)

        print("4) Exit")
        print()
        time.sleep(1)

        choice = input("\nEnter your choice (1 - 4): ")

        if choice == '1':
            display_question1()

        elif choice == '2':
            display_question2()

        elif choice == '3':
            display_question3()

        elif choice == '4':
            print('\nThank you! Goodbye.')
            break

        else:
            print("\nInvalid choice! Please enter 1, 2, 3, or 4")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()



