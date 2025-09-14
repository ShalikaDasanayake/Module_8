# The program that ask user to enter the ICAO code of an airport to fetch and prints out the corresponding airport name and location (town)
from selectors import SelectSelector

import mysql.connector

# Connect to MariaDB
connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    database="flight_game",
    user="root",
    password="shalika123",
)

def search_for_airport(icao):
    sql = f"select name, municipality from airport where ident = '{icao}';"

    cursor = connection.cursor()
    cursor.execute(sql)
    database_data = cursor.fetchall()
    if len (database_data) > 0:
        for data in database_data:
            print(f"Airport Name: {data[0]}")
            print(f"Location (Town): {data[1]}")
    else:
        print(f"No data found")

user_input = input("Enter ICAO code: ")
search_for_airport(user_input)