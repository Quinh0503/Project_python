import mysql.connector
from mysql.connector import Error
from databases.mysql import DatabaseConnectionManager
from flask import Flask, jsonify
import time 
import random

class CustomersDao:
    def __init__(self):
        self.db = DatabaseConnectionManager.get_instance()

    def get_all_customers(self, filter=None, options=None, search=None):
        connection = self.db.get_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)

                # Thiết lập mặc định cho options
                page = options.get("page", 1) if options else 1
                limit = options.get("limit", 10) if options else 10
                sort_by = options.get("sort_by", "id") if options else "id"
                order = options.get("order", "asc") if options else "asc"

                offset = (page - 1) * limit

                # Xây dựng truy vấn
                query = "SELECT * FROM customers"
                query_params = []

                conditions = []
                if filter:
                    for key, value in filter.items():
                        conditions.append(f"{key} = %s")
                        query_params.append(value)

                if search:
                    conditions.append("name LIKE %s")
                    query_params.append(f"%{search}%")

                if conditions:
                    query += " WHERE " + " AND ".join(conditions)

                query += f" ORDER BY {sort_by} {order.upper()} LIMIT %s OFFSET %s"
                query_params.extend([limit, offset])

                cursor.execute(query, query_params)
                customers = cursor.fetchall()
                return customers
            except Error as e:
                print(f"Error fetching customers: {e}")
                return None
            finally:
                cursor.close()
                connection.close()
                

    def get_customer_by_id(self, customer_id):
        connection = self.db.get_connection()
        if not connection:
            return None
        cur = connection.cursor(dictionary=True)
        cur.execute("SELECT * FROM customers WHERE id = %s", (customer_id,))
        customer = cur.fetchone()
        cur.close()
        connection.close()
        return customer

    def create_customer(self, name, email, phone):
        connection = self.db.get_connection()
        if not connection:
            return {"success": False, "message": "DB connection failed"}

        try:
            cursor = connection.cursor(dictionary=True)
            # Kiểm tra email đã tồn tại chưa
            cursor.execute("SELECT * FROM customers WHERE email = %s", (email,))
            if cursor.fetchone():
                return {"success": False, "message": "Email already exists"}

            # Chèn dữ liệu mới
            cursor = connection.cursor()
            cursor.execute("INSERT INTO customers (name, email, phone) VALUES (%s, %s, %s)",
                        (name, email, phone))
            connection.commit()
            return {"success": True}
        except Error as e:
            print(f"Error creating customer: {e}")
            return {"success": False, "message": str(e)}
        finally:
            cursor.close()
            connection.close()


    def update_customer(self, customer_id, name, email, phone):
        connection = self.db.get_connection()
        if not connection:
            return
        cur = connection.cursor()
        cur.execute("UPDATE customers SET name = %s, email = %s, phone = %s WHERE id = %s",
                    (name, email, phone, customer_id))
        connection.commit()
        cur.close()
        connection.close()

    def delete_customer(self, customer_id):
        connection = self.db.get_connection()
        if not connection:
            return
        cur = connection.cursor()
        cur.execute("DELETE FROM customers WHERE id = %s", (customer_id,))
        connection.commit()
        cur.close()
        connection.close()
