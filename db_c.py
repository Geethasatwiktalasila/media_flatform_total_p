import mysql.connector

conn_obj = mysql.connector.connect(
    host="localhost",
    database="media",
    port=3306,
    user="root",
    password="satwik@1916"
)

cursor_obj = conn_obj.cursor(dictionary=True)

cursor_obj.execute("""
CREATE TABLE IF NOT EXISTS users3(
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(100)
)
""")

cursor_obj.execute("""
CREATE TABLE IF NOT EXISTS files3(
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    file_name VARCHAR(255),
    file_type VARCHAR(100),
    file_url TEXT,
    upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users3(id)
)
""")

conn_obj.commit()