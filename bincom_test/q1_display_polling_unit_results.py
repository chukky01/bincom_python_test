
from database import get_connection, close_connection

def get_all_polling_units():
    #get connection from database
    connection = get_connection()

    #check connection success
    if connection is None:
        return[]

    try:
        #execute SQL query by creating cursor object
        cursor = connection.cursor(dictionary=True)

        #get polling unit ID and with SQL query
        query = """
            SELECT uniqueid, polling_unit_name
            FROM polling_unit
            WHERE polling_unit_name != ''
            ORDER BY uniqueid
        """

        #execut query
        cursor.execute(query)

        #Fetch and store all results in list form
        polling_units = cursor.fetchall()

        #return polling unit list
        return polling_units

    except Exception as e:
        #print any error that happens
        print(f"Error fetching polling units: {e}")
        return []

    finally:
        #close cursor and connection
        cursor.close()
        close_connection(connection)

def get_polling_unit_results(polling_unit_id):
    #gets election results for a specific unit
    #returns all parties with their scores for that polling unit

    #get database connection
    connection = get_connection()

    #check connection success
    if connection is None:
        return []

    try:
        cursor = connection.cursor(dictionary=True) #create cursor

        #use sql query to get results for a specific polling unit
        query="""
            SELECT party_abbreviation, party_score, entered_by_user, date_entered
            FROM announced_pu_results
            WHERE polling_unit_uniqueid = %s
            ORDER BY party_score DESC
        """
        cursor.execute(query,(polling_unit_id,))

        #get all results
        results = cursor.fetchall()

        return results

    except Exception as e:
        print(f"Error fetching results: {e}")
        return []

    finally:
        cursor.close()
        close_connection(connection)

def display_question1():
    print("****")
    print("Question 1")
    print("****")

    #get all polling units
    polling_units = get_all_polling_units()

    if not polling_units:
        print("No polling units found in database.")
        return

    print("****")
    print("\n Available Polling Units:")
    print("****")

    for i, pu in enumerate(polling_units, 1):
        print(f"{i}) ID: {pu['uniqueid']} - {pu['polling_unit_name']}")

    try:
        #Get user input, convert to integer
        choice = int(input("\nEnter the number of polling unit to view(or 0 to go back) "))

        if choice == 0:
            return

        if choice < 1 or choice > len(polling_units):
            print("You picked an Invalid choice!")
            return

        selected_pu = polling_units[choice - 1]
        polling_unit_id = selected_pu['uniqueid']
        polling_unit_name = selected_pu['polling_unit_name']

        results = get_polling_unit_results(polling_unit_id)

        print(f"RESULT FOR: {polling_unit_name} (ID:{polling_unit_id})")

        if not results:
            print("No result found for this polling unit.")
        else:
            print(f"{'Party':<20} {'Score':<15} {'Entered By':<25} {'Date:<20'}")

            for result in results:
                print(f"{result['party_abbreviation']:<20}"
                      f"{result['party_score']:<15}"
                      f"{result['entered_by_user']:<25}"
                      f"{result['date_entered']:<20}")

                #print total votes
                total_votes = sum(r['party_score'] for r in results)
                print(f"{'TOTAL VOTES':<20} {total_votes:<15}")

            print()

    except ValueError:
        print("Invalid input! Please enter a valid number.")

    except Exception as e:
        print(f"An error occured: {e}")

if __name__ == "__main__":
    display_question1()

