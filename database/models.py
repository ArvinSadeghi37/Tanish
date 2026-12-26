from connection import get_connection


def add_item( item_name , item_category, item_unit):
    db = get_connection()
    cursor = db.cursor()
    cursor.execute('''
        INSERT INTO Items( item_name , item_category , item_unit)
        VALUES(?,?,?,?)''', ( item_name , item_category , item_unit))
    
    try:
        db.commit()
    finally:
        db.close()


def get_all_items():
    db = get_connection()
    try:
        cursor = db.cursor()   
        cursor.execute("SELECT * FROM items")
        all_items = cursor.fetchall()

         #returns an list object
        return all_items
    finally:
        db.close()


def get_item_by_id(user_id):
    db = get_connection()
    try:
        cursor = db.cursor()
        cursor.execute(''' SELECT item_name , item_category , item_unit FROM Items WHERE id=?''' , (user_id))
        item = cursor.fetchone()
        return item
    finally:
        db.close()
