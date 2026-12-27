import sqlite3

def get_connection():

    db = sqlite3.connect('db.sqlite3')
    db.execute("PRAGMA foreign_keys = ON")
    return db
    
