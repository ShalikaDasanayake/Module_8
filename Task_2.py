# The program that ask user to enter the area code and prints out the airports located in that country ordered by airport type.

import mysql.connector

# Connect to MariaDB
connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    database="flight_game",
    user="root",
    password="shalika123",
)

def airport_by_code(area_code):
    sql = f"SELECT type FROM airport WHERE iso_country = '{area_code}';"

    cursor = connection.cursor()
    cursor.execute(sql)
    database_data = cursor.fetchall()
    if len (database_data) > 0:
        print(f"Airports located in {area_code}:")
        for data in database_data:
            print(f" Airport type: {data[0]}")
    else:
        print("No data found")

user_input = input("Enter area code: ")
airport_by_code(user_input)