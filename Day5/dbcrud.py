import os
from dotenv import load_dotenv
from mysql.connector import *

load_dotenv()

def getConnection():
    return connect(
        host = os.getenv("DB_HOST"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        database = os.getenv("DB_NAME")
    )

def offerNewCard(**kwargs):
    number = kwargs.get("number")
    name =  kwargs.get("name")
    cvv = kwargs.get("cvv")
    bal = kwargs.get("bal")

    con = getConnection()

    qry ="insert into creditcard (number, name, cvv, bal) values (%s, %s, %s, %s)"
    cursor = con.cursor()
    cursor.execute(qry, (number, name, cvv, bal))   
    con.commit()
    con.close()
    print("Card added successfully")

print(offerNewCard(number = "1234567890123456", name = "Sushamita Patil", cvv = "123", bal = 10000))   