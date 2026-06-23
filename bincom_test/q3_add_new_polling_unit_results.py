
from database import get_connection, close_connection
from datetime import datetime

def get_all_parties():
    connection = get_connection()

    if connection is None:
        return []
    try:
        cursor = connection.cursor(dictionary=True)

        query = "SELECT partyid, partyname FROM party ORDER BY partyid"

        cursor.execute(query)
        parties = cursor.fetchall()

        return parties

    except Exception as e:
        print(f"Error fetching parties: {e}")
        return[]

    finally:
        cursor.close()
        close_connection(connection)

def get_polling_units_for_entry():
    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor(dictionary=True)

        query="""
            SELECT pu.uniqueid, pu.polling_unit_name
            FROM polling_unit pu
            LEFT JOIN announced_pu_results pu_result
                ON pu.uniqueid = pu_result.polling_unit_uniqueid
            WHERE pu_result.result_id IS NULL
            AND pu.polling_unit_name != ''
            ORDER BY pu.uniqueid
        """

        cursor.execute(query)
        polling_units = cursor.fetchall()

        return polling_units
    except Exception as e:
        print(f"Error fetching polling units: {e}")
        return []

    finally:
        cursor.close()
        close_connection(connection)

def insert_polling_unit_results(polling_unit_id, party_scores, entered_by):
    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        #get current date and time
        date_entered = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        user_ip = '127.0.0.1'

        #Insert a row for each party
        for party_id, score in party_scores.items():
            query="""
                INSERT INTO announced_pu_results
                (polling_unit_uniqueid, party_abbreviation, party_score,
                 entered_by_user, date_entered, user_ip_address)
                 VALUES (%s, %s, %s, %s, %s, %s)
            """
            #Execute the insert
            cursor.execute(query,(
                polling_unit_id,
                party_id,
                score,
                entered_by,
                date_entered,
                user_ip
            ))
        connection.commit()

        return True

    except Exception as e:
        connection.rollback()
        print(f"Error inserting results: {e}")
        return False

    finally:
        cursor.close()
        close_connection(connection)

def display_question3():
    print()
    print("Question 3: ADD NEW POLLING UNIT RESULTS")
    print()

    polling_units = get_polling_units_for_entry()

    if not polling_units:
        print("No polling units available for entry.")
        print("All polling units already have results.")
        return

    print("Polling Units without Results:")
    print()

    for i, pu in enumerate(polling_units, 1):
        print(f"{i}) ID: {pu['uniqueid']} - {pu['polling_unit_name']}")

    print()

    try:
        choice = int(input("\nSelect polling unit number (or press 0 to cancel) "))

        if choice == 0:
            return

        if choice < 1 or choice > len(polling_units):
            print("That was an Invalid choice!")
            return

        selected_pu = polling_units[choice - 1]
        polling_unit_id = selected_pu['uniqueid']
        polling_unit_name = selected_pu['polling_unit_name']

        print(f"\nSelected: {polling_unit_name}")

        parties = get_all_parties()

        if not parties:
            print("No parties were found in the database.")
            return

        entered_by = input("\nEnter your name (the person entering the data): ")

        party_scores = {}

        print("\nEnter scores for each party:")
        print()

        for party in parties:
            party_id = party['partyid']
            party_name = party['partyname']

            while True:
                try:
                    score = int(input(f"{party_name}: "))

                    if score < 0:
                        print("Score cannot be of negative value. Try again.")
                        continue

                    party_scores[party_id] = score
                    break

                except ValueError:
                    print("Please enter a valid number.")

        print()
        print("CONFIRMATION")
        print()
        print(f"Polling Unit: {polling_unit_name} (ID: {polling_unit_id})")
        print(f"Entered By: {entered_by}")
        print("\nScores:")

        for party_id, score in party_scores.items():
            print(f" {party_id}: {score}")

        confirm = input("\nDo you want to save these results? (yes/no): ").lower()

        if confirm == 'yes':
            success = insert_polling_unit_results(
                polling_unit_id,
                party_scores,
                entered_by
            )

            if success:
                print("\n Results saved successfully!")
            else:
                print("\n Failed to save results.")
        else:
            print("\nOperation cancelled.")

        print()

    except ValueError:
        print("Invalid input! Please enter a number.")
    except Exception as e:
        print(f"A error has occured: {e}")

if __name__ == "__main__":
    display_question3()