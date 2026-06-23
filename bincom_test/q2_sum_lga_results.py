
from database import get_connection, close_connection

def get_all_lgas():
    connection = get_connection()

    if connection is None:
        return[]

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT uniqueid, lga_name
            FROM lga
            ORDER BY lga_name
        """

        cursor.execute(query)
        lgas = cursor.fetchall()

        return lgas

    except Exception as e:
        print(f"Error fetching LGAs: {e}")
        return[]

    finally:
        cursor.close()
        close_connection(connection)

def get_lga_total_results(lga_id):
    connection = get_connection()

    if connection is None:
        return[]

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                pu_result.party_abbreviation,
                SUM(pu_result.party_score) as total_score,
                COUNT(DISTINCT pu_result.polling_unit_uniqueid) as polling_units_count
            FROM announced_pu_results pu_result
            INNER JOIN polling_unit pu ON pu_result.polling_unit_uniqueid = pu.uniqueid
            WHERE pu.lga_id = %s
            GROUP BY pu_result.party_abbreviation
            ORDER BY total_score DESC
        """
        cursor.execute(query, (lga_id,))
        results = cursor.fetchall()

        return results

    except Exception as e:
        print(f"Error calculating LGA results: {e}")
        return[]

    finally:
        cursor.close()
        close_connection(connection)

def display_question2():
    print()
    print("Question 2: TOTAL LGA RESULTS(Calculated from polling units)")

    lgas = get_all_lgas()

    if not lgas:
        print("No LGAs found in database.")
        return

    print("\nAvailable Local Government Areas: ")

    for i, lga in enumerate(lgas, 1):
        print(f"{i}) ID: {lga['uniqueid']} - {lga['lga_name']}")

    try:
        choice = int(input("\nEnter the number of LGA to view(or 0 to go back): "))

        if choice == 0:
            return

        if choice < 1 or choice > len(lgas):
            print("Invalid choice!")
            return

        selected_lga = lgas[choice - 1]
        lga_id = selected_lga['uniqueid']
        lga_name = selected_lga['lga_name']

        results = get_lga_total_results(lga_id)

        print()
        print(f"TOTAL RESULTS FOR LGA: {lga_name}")
        print("(Calculated by summing all polling units)")
        print()

        if not results:
            print("No results found for this LGA.")
        else:
            print(f"{'Party':<20} {'Total Score':<28} {'Polling Units':<20}")
            print()

            total_votes = 0

            for result in results:
                print(f"{result['party_abbreviation']:<20}"
                        f"{result['total_score']:<20}"
                        f"{result['polling_units_count']:<20}")
                total_votes += result['total_score']

            print()
            print(f"{'GRAND TOTAL':<20} {total_votes:<20}")
            print()
    except ValueError:
        print("Invalid input! Please enter a number.")
    except Exception as e:
        print(f"An error has occured: {e}")

if __name__ == "__main__":
    display_question2()