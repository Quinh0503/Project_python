import mysql.connector
from mysql.connector import Error
from databases.mysql import DatabaseConnectionManager
from flask import Flask, jsonify
import time 
import random

class OrderDao:
    def __init__(self):
        self.db_connection_manager = DatabaseConnectionManager.get_instance()
        

    def get_all_orders_by_user_id(self, user_id):
        cursor = self.db.cursor()
        cursor.execute("select * from orders where user_id = %s", (user_id,))
        return cursor. fetchall()
    

    def get_all_orders(self):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM orders")
        return cursor.fetchall()

    def get_orders_by_user_id(self, user_id):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM orders WHERE user_id = %s", (user_id,))
        return cursor.fetchall()
    
    def create(self, order):
        connection = self.db_connection_manager.get_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                query = """
                    INSERT INTO order (total, created_at, updated_at)
                    VALUES (%s, %s, %s)
                """
                cursor.execute(query, (
                    order['total'], order['created_at'], order['update_at'] ))
                connection.commit()  # Cần commit để lưu thay đổi vào DB
                order_id = cursor.lastrowid  # Lấy ID của bản ghi vừa thêm
                return self.findById(order_id)  # Trả về sản phẩm vừa tạo
            except Error as e:
                print(f"Error creating order: {e}")
                return None
            finally:
                cursor.close()
                self.db_connection_manager.close(connection)

    def findById(self, order_id):
        connection = self.db_connection_manager.get_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                query = "SELECT * FROM order WHERE id = %s"
                cursor.execute(query, (order_id,))
                product = cursor.fetchone()
                return product
            except Error as e:
                print(f"Error fetching order: {e}")
                return None
            finally:
                cursor.close()
                self.db_connection_manager.close(connection) 


    def update(self, order_id, order):
        connection = self.db_connection_manager.get_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                query = "UPDATE order SET total=%s, created_at=%s, updated_at=%s WHERE id=%s"
                
                cursor.execute(query, (
                    (order['total'], order['created_at'], order['updated_at'], order_id), 
                ))
                connection.commit()  # Cần commit để lưu thay đổi
                return self.findById(order_id)  # Trả về sản phẩm sau khi cập nhật
            except Error as e:
                print(f"Error updating order: {e}")
                return None
            finally:
                cursor.close()
                self.db_connection_manager.close(connection)
 

    def delete(self, order_id):
        connection = self.db_connection_manager.get_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                query = "DELETE FROM order WHERE id = %s"
                cursor.execute(query, (order_id,))
                connection.commit()  # Cần commit để thực hiện xóa
                return cursor.rowcount > 0  # Trả về True nếu xóa thành công, False nếu không
            except Error as e:
                print(f"Error deleting order: {e}")
                return False
            finally:
                cursor.close()
                self.db_connection_manager.close(connection)
