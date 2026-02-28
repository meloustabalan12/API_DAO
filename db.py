import mysql.connector
from mysql.connector import Error 
from config import DB_CONFIG

def get_connection():

    """
    Cree et retourne une nouvelle connexion MYSQL.
    Leve une exception si la connexion echoue. 
    """

    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Erreur connexion MySQL : {e}")
        raise