
from Database.Db_Connection import get_db_connection


def get_product_by_id(record_id):
    connection= get_db_connection()
    print("type of connection ", type(connection))
    cursor= connection.cursor(dictionary=True)
    sql="""SELECT *
FROM products
WHERE product_id = %s"""
    cursor.execute(sql, (record_id,))
    result= cursor.fetchone()
    connection.close()
    return result

def get_product_by_name(product_name):
    connection= get_db_connection()
    cursor = connection.cursor(dictionary=True)
    sql = """SELECT *
    FROM products
    WHERE product_name = %s"""
    cursor.execute(sql, (product_name,))
    result = cursor.fetchone()
    connection.close()
    return result


if __name__ == '__main__':
    result= get_product_by_id('1')
    product_id= get_product_by_name("Cotton")
    print(result)
    print(product_id)

