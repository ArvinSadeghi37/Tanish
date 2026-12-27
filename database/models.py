from connection import get_connection


def add_item( item_name , item_category, item_unit):
    db = get_connection()
    cursor = db.cursor()
    cursor.execute('''
        INSERT INTO Items( item_name , item_category , item_unit)
        VALUES(?,?,?)''', ( item_name , item_category , item_unit))
    
    try:
        db.commit()
    finally:
        db.close()


def get_all_items():
    db = get_connection()
    try:
        cursor = db.cursor()   
        cursor.execute("SELECT * FROM Items")
        all_items = cursor.fetchall()

         #returns an list object containing tuples
        return all_items
    finally:
        db.close()


def get_item_by_id(id):
    db = get_connection()
    try:
        cursor = db.cursor()
        cursor.execute(''' SELECT item_name , item_category , item_unit FROM Items WHERE id=?''' , (id,))
        item = cursor.fetchone()
        # if found returns a tuple and if not returns NONE
        return item
    finally:
        db.close()


def update_item(id , item_name , item_category , item_unit):
    db = get_connection()

    try:
        cursor = db.cursor()
        cursor.execute(''' UPDATE Items SET item_name = ? , item_category=? , item_unit=? WHERE id = ?''' , (item_name , item_category , item_unit , id))

        affected = cursor.rowcount
        db.commit()
        return affected 
      
    finally:
        db.close()

def delete_item(id):
    db = get_connection()
    try:
        cursor = db.cursor()
        cursor.execute(''' DELETE FROM Items WHERE id= ?''' , (id,))
        affected = cursor.rowcount
        db.commit()
        return affected
        
    finally:
        db.close()
        

def add_model(model_name):
    db = get_connection()
    cursor = db.cursor()
    try:
        cursor.execute('''
            INSERT INTO Models (model_name) VALUES(?)''', (model_name,))
        db.commit()
    finally:
        db.close()


def get_all_models():
    
    db = get_connection()
    try:
        cursor = db.cursor()   
        cursor.execute("SELECT * FROM Models")
        all_models = cursor.fetchall()

         #returns an list object containing tuples
        return all_models
    finally:
        db.close()


def get_model_by_id(id):
    db = get_connection()
    try:
        cursor = db.cursor()
        cursor.execute(''' SELECT * FROM Models WHERE id=?''' , (id,))
        item = cursor.fetchone()
        # if found returns a tuple and if not returns NONE
        return item
    finally:
        db.close()

    
def update_model(id , model_name):
    db = get_connection()

    try:
        cursor = db.cursor()
        cursor.execute(''' UPDATE Models SET model_name = ? WHERE id = ?''' , (model_name , id))

        affected = cursor.rowcount
        db.commit()
        return affected 
      
    finally:
        db.close()


def delete_model(id):
    db = get_connection()
    try:
        cursor = db.cursor()
        cursor.execute(''' DELETE FROM Models WHERE id= ?''' , (id,))
        affected = cursor.rowcount
        db.commit()
        return affected

    finally:
        db.close()


def add_item_to_model(model_id , item_id , quantity):
    db = get_connection()
    try:
        cursor = db.cursor()
        cursor.execute(''' INSERT INTO Model_Items (model_id , item_id , quantity) VALUES(?,?,?)''' , (model_id , item_id , quantity))
        db.commit()
    finally:
        db.close()

def get_model_items(model_id):
    db = get_connection()
    try:
        cursor = db.cursor()
        cursor.execute('''SELECT
            Items.id, 
            Items.item_name,
            Items.item_category,
            Items.item_unit,
            Model_Items.quantity
        FROM Model_Items 
        INNER JOIN Items
            ON Items.id = Model_Items.item_id 
            WHERE Model_Items.model_id = ?
            ''' ,  (model_id,))
        
        items_of_model = cursor.fetchall()
        return items_of_model
    
    finally:
        db.close()

def update_model_item(model_id , item_id , quantity):
    db = get_connection()
    cursor = db.cursor()
    try:
        cursor.execute(''' UPDATE Model_Items SET QUANTITY = ? WHERE model_id=? AND item_id = ?''' ,(quantity , model_id , item_id))
        affected = cursor.rowcount
        db.commit()
        return affected
    finally:
        db.close()

def delete_item_from_model(model_id, item_id):
    db = get_connection()
    try:
        cursor = db.cursor()
        cursor.execute('''
            DELETE FROM Model_Items
            WHERE model_id = ? AND item_id = ?
        ''', (model_id, item_id))

        affected = cursor.rowcount
        db.commit()
        return affected
    finally:
        db.close()