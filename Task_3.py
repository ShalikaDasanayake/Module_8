
import mysql.connector
from geopy.distance import geodesic

connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    database="flight_game",
    user="root",
    password="shalika123",
)

cursor = connection.cursor()

def get_coordinates(ident):
    cursor.execute(f"SELECT latitude_deg, longitude_deg FROM airport WHERE ident='{ident}'")
    result = cursor.fetchone()
    return (result[0], result[1]) if result else None

def distance_between_airports(icao1, icao2):
    coords1 = get_coordinates(icao1)
    coords2 = get_coordinates(icao2)
    if coords1 and coords2:
        dist = geodesic(coords1, coords2).km
        print(f"Distance between {icao1} and {icao2}: {dist:.2f} km")
    else:
        print("No coordinates found")

icao1 = input("Enter ICAO code_01: ")
icao2 = input("Enter ICAO code_02: ")
distance_between_airports(icao1, icao2)