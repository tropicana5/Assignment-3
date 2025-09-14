##An API (Application Programming Interface) is a set of rules and protocols that allows one piece of software to interact with another.

#A Web API (like REST APIs) enables communication between clients (e.g., your Python script) and servers over the internet.

#You typically send a request (like GET, POST, etc.), and the API responds with data (often in JSON format).

##Making a GET request with the requests library in Python##

#The requests library makes it very easy to call APIs.

import requests

Example: Making a GET request to a public API
url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url)  # Send GET request
    response.raise_for_status()   # Raise error if the request failed (e.g., 404 or 500)

     Parse JSON response
    data = response.json()
    print("✅ API Response:", data)
except requests.exceptions.RequestException as e:
    print("❌ Error while making GET request:", e)

    #####3. Connecting to a SQLite Database in Python#####
SQLite is a lightweight, file-based database. Python comes with built-in support via the sqlite3 module.

Steps:

#1Import the library

import sqlite3


#2Connect to the database

conn = sqlite3.connect("example.db")


If example.db doesn’t exist, it will be created.

conn is the connection object.

#3Create a cursor

cursor = conn.cursor()


A cursor lets you execute SQL queries.

#4Execute SQL commands

cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")
cursor.execute("INSERT INTO users (name) VALUES (?)", ("Alice",))


#5Commit changes

conn.commit()


#Saves changes to the database.

#6Fetch results (for SELECT queries)

cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()
for row in rows:
    print(row)


#7Close the connection

conn.close()


#Frees resources when done