import mysql.connector
from mysql.connector import Error
from databases.mysql import DatabaseConnectionManager
from flask import Flask, jsonify
import time 
import random



class ProductDAO:
    def __init__(self):
        self.db_connection_manager = DatabaseConnectionManager.get_instance()

    def create(self, product):
        connection = self.db_connection_manager.get_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                query = """
                    INSERT INTO product (name, description, cover, quantity, price)
                    VALUES (%s, %s, %s, %s, %s)
                """
                cursor.execute(query, (
                    product['name'], product['description'], product['cover'], product['quantity'], product['price'] ))
                connection.commit()  # Cần commit để lưu thay đổi vào DB
                product_id = cursor.lastrowid  # Lấy ID của bản ghi vừa thêm
                return self.findById(product_id)  # Trả về sản phẩm vừa tạo
            except Error as e:
                print(f"Error creating product: {e}")
                return None
            finally:
                cursor.close()
                self.db_connection_manager.close(connection)


    def findById(self, product_id):
        connection = self.db_connection_manager.get_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                query = "SELECT * FROM product WHERE id = %s"
                cursor.execute(query, (product_id,))
                product = cursor.fetchone()
                return product
            except Error as e:
                print(f"Error fetching product: {e}")
                return None
            finally:
                cursor.close()
                self.db_connection_manager.close(connection) 


    def update(self, product_id, product):
        connection = self.db_connection_manager.get_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                query = """
                    UPDATE product
                    SET name = %s, description = %s, updated_at = %s, 
                        cover = %s, quantity = %s, price = %s
                    WHERE id = %s
                """
                cursor.execute(query, (
                    product['name'], product['description'], product['updated_at'],
                    product['cover'], product['quantity'], product['price'], 
                    product_id
                ))
                connection.commit()  # Cần commit để lưu thay đổi
                return self.findById(product_id)  # Trả về sản phẩm sau khi cập nhật
            except Error as e:
                print(f"Error updating product: {e}")
                return None
            finally:
                cursor.close()
                self.db_connection_manager.close(connection)
 

    def delete(self, product_id):
        connection = self.db_connection_manager.get_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                query = "DELETE FROM product WHERE id = %s"
                cursor.execute(query, (product_id,))
                connection.commit()  # Cần commit để thực hiện xóa
                return cursor.rowcount > 0  # Trả về True nếu xóa thành công, False nếu không
            except Error as e:
                print(f"Error deleting product: {e}")
                return False
            finally:
                cursor.close()
                self.db_connection_manager.close(connection)

    def listProducts(self, filter=None, options=None, search=None ):
        connection = self.db_connection_manager.get_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)

                # Thiết lập giá trị mặc định cho options
                page = options.get("page", 1) if options else 1
                limit = options.get("limit", 10) if options else 10
                sort_by = options.get("sort_by", "created_at") if options else "created_at"
                order = options.get("order", "desc") if options else "desc"

                # Tính toán offset để phân trang
                offset = (page - 1) * limit

                # Xây dựng truy vấn SQL
                query = f"SELECT * FROM product"
                query_params = []

                # Xử lý bộ lọc
                conditions = []
                if filter:
                    for key, value in filter.items():
                        conditions.append(f"{key} = %s")
                        query_params.append(value)

                # Xử lý tìm kiếm theo tên sản phẩm
                if search:
                    conditions.append("name LIKE %s")
                    query_params.append(f"%{search}%")  # Tìm kiếm chứa từ khóa
                
                # Thêm điều kiện WHERE nếu có
                if conditions:
                    query += " WHERE " + " AND ".join(conditions)

                # Thêm sắp xếp, phân trang
                query += f" ORDER BY {sort_by} {order.upper()} LIMIT %s OFFSET %s"
                query_params.extend([limit, offset])
               
                # Thực thi truy vấn
                cursor.execute(query, query_params)
                products = cursor.fetchall()

                # Trả về danh sách sản phẩm
                return products
            except Error as e:
                print(f"Error fetching products: {e}")
                return None
            finally:
                cursor.close()
                self.db_connection_manager.close(connection)
    

# Khởi tạo kết nối đến database
    def measure_query_time(self):
        connection = self.db_connection_manager.get_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                query = "SELECT * FROM product ORDER BY created_at DESC LIMIT 10 OFFSET 1000000"

                start_time = time.time()
                cursor.execute(query)
                products = cursor.fetchall()
                end_time = time.time()

                print(f"Query executed in {end_time - start_time:.6f} seconds")
                return products
            except Exception as e:
                print(f"Query error: {e}")
                return None
            finally:
                cursor.close()
                self.db_connection_manager.close(connection)

