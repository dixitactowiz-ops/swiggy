import mysql.connector

# connect to MySQL database
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="actowiz",
    database="swiggy_json"
)

cursor = conn.cursor()

# create table if not exists
sql_query="""
CREATE TABLE IF NOT EXISTS hotel_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    hotel_name VARCHAR(255),
    hotel_url TEXT,
    item_name VARCHAR(255),
    price DECIMAL(10,2),
    is_veg BOOLEAN,
    rating VARCHAR(5),
    review_count VARCHAR(5),
    image_url TEXT,
    min_time INT,
    max_time INT,
    discount VARCHAR(50),
    offer VARCHAR(50),
    final_price DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""
cursor.execute(sql_query)

# function to insert JSON data into table
def insert_data(jsondata):
    try:
        cursor = conn.cursor()

        # insert query
        query = """
        INSERT INTO hotel_items (
            hotel_name, hotel_url, item_name, price, is_veg, rating,
            review_count, image_url, min_time, max_time, discount, offer, final_price
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        # map JSON data to table fields
        data = (
            jsondata.get("hotel_name"),
            jsondata.get("hotel_url"),
            jsondata.get("Item_name"),      
            jsondata.get("Price"),          
            jsondata.get("IsVeg"),          
            jsondata.get("Rating"),         
            jsondata.get("Review"), 
            jsondata.get("ImageUrl"),       
            jsondata.get("MinimumTime"),    
            jsondata.get("maxTime"),
            jsondata.get("discount"),
            jsondata.get("offer"),
            jsondata.get("final_price")
        )

        cursor.execute(query, data)
        conn.commit()  # save changes

        print("Data inserted successfully")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()  # close cursor