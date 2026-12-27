
from connection import get_connection


def init_db():
    db = get_connection()


    cursor = db.cursor()

    #database of all cost items
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Items(
        id INTEGER PRIMARY KEY,
        item_name TEXT NOT NULL,
        item_category TEXT NOT NULL,
        item_unit TEXT NOT NULL)
    ''')
    


    #database for models
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Models(
        id INTEGER PRIMARY KEY,
        model_name TEXT NOT NULL)
    ''')
    


    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Model_Items(
        model_id INTEGER ,
        item_id INTEGER,
        quantity REAL NOT NULL,

        PRIMARY KEY (model_id , item_id),

        FOREIGN KEY (model_id) REFERENCES Models(id),
        FOREIGN KEY (item_id) REFERENCES Items(id)
    )
    ''')

    try:
        db.commit()
    finally:
        db.close()

if __name__== "__main__":
    init_db()

 

