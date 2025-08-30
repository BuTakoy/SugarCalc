import sqlite3

connection = sqlite3.connect('mydb.db')
cursor = connection.cursor()
 
def createDB():
    with connection:
        cursor.execute('''CREATE TABLE IF NOT EXISTS MealList(
        id INTEGER PRIMARY KEY,
        Date TEXT NOT NULL,
        Prodname TEXT NOT NULL,
        Weight FLOAT NOT NULL
        )''')
        cursor.execute('''CREATE TABLE IF NOT EXISTS Meal(
        id INTEGER PRIMARY KEY,
        Date TEXT NOT NULL,
        ProductList TEXT NOT NULL,
        Weight0 TEXT,
        Weight1 TEXT,
        Weight2 TEXT,
        Weight3 TEXT,
        Weight4 TEXT,
        Weight5 TEXT,
        Sugar FLOAT NOT NULL,
        BelkiSum FLOAT, 
        GirySum FLOAT,
        UglevodySum FLOAT,
        KkallSum FLOAT,
        FCHI FLOAT,
        Koef FLOAT,
        Target FLOAT,
        Doze FLOAT,
        Pause FLOAT)''')
        cursor.execute('''CREATE TABLE IF NOT EXISTS Products(
        id INTEGER PRIMARY KEY,
        Prodname TEXT NOT NULL,
        Belki FLOAT, 
        Giry FLOAT,
        Uglevody FLOAT,
        Kkall FLOAT)''')
        cursor.execute('''CREATE TABLE IF NOT EXISTS Parameters(
        id INTEGER PRIMARY KEY,
        Name TEXT NOT NULL,
        ValueF FLOAT)''')
        cursor.execute('SELECT EXISTS(SELECT ValueF FROM Parameters WHERE name = "FCHI")')
        res=cursor.fetchone()
        if res[0] ==0:
            cursor.execute('INSERT INTO Parameters (Name, ValueF) VALUES (?, ?)', ('FCHI', 1))
            cursor.execute('INSERT INTO Parameters (Name, ValueF) VALUES (?, ?)', ('Koef', 1))
            cursor.execute('INSERT INTO Parameters (Name, ValueF) VALUES (?, ?)', ('GluTarget', 5.5))
            cursor.execute('INSERT INTO Parameters (Name, ValueF) VALUES (?, ?)', ('Weight', 35))
            cursor.execute('INSERT INTO Parameters (Name, ValueF) VALUES (?, ?)', ('Age', 10))
            cursor.execute('INSERT INTO Parameters (Name, ValueF) VALUES (?, ?)', ('Height', 140))
            cursor.execute('INSERT INTO Parameters (Name, ValueF) VALUES (?, ?)', ('Activ', 1.55))
            connection.commit()

def save_record_meal(Date, ProductList, Weight0, Weight1, Weight2, Weight3, Weight4, Weight5, Sugar, BelkiSum, GirySum, UglevodySum, KkallSum, FCHI, Koef, Target, Doze, Pause):
    sql='INSERT INTO Meal (Date, ProductList, Weight0, Weight1, Weight2, Weight3, Weight4, Weight5, Sugar, BelkiSum, GirySum, UglevodySum, KkallSum, FCHI, Koef, Target, Doze, Pause) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)'
    val=(Date, ProductList, Weight0, Weight1, Weight2, Weight3, Weight4, Weight5, Sugar, BelkiSum, GirySum, UglevodySum, KkallSum, FCHI, Koef, Target, Doze, Pause)
    with connection:
        cursor.execute(sql, val)
        

