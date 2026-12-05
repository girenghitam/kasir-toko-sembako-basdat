import  mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user='root',
    password='190407',
    database='kasir_toko_sembako'
)

if db.is_connected():
    print("Database Sudah Terhubung")

cursor = db.cursor()

cursor.execute("SELECT * FROM barang")

hasil = cursor.fetchall()

for data in hasil:
    print(data)

cursor.close()
db.close()    