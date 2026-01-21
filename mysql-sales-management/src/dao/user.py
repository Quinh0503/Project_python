import mysql.connector
from mysql.connector import Error
from databases.mysql import DatabaseConnectionManager
from flask import Flask, jsonify
from werkzeug.security import generate_password_hash, check_password_hash


class UserDao:
    def __init__(self):
        self.db_connection_manager = DatabaseConnectionManager.get_instance()
        self.db = self.db_connection_manager 

    def get_user_profile_by_id(self, user_id):
        cur = self.db.connection.cursor()
        cur.execute("SELECT id, username, role FROM users WHERE id = %s", (user_id,))
        user = cur.fetchone()
        cur.close()
        if user:
            return {'id': user[0], 'username': user[1], 'role': user[2]}
        return None
    
# Điểm danh bằng nhận diện khuôn mặt và thiết bị di động
    def get_user_by_username(self, username):
        cur = self.db.connection.cursor()
        cur.execute("SELECT id, username, password, role FROM users WHERE username = %s", (username,))
        user = cur.fetchone()
        cur.close()
        if user:
            return {'id': user[0], 'username': user[1], 'password': user[2], 'role': user[3]}
        return None

    def create_user(self, username, password, role):
        hashed_password = generate_password_hash(password)
        cur = self.db.connection.cursor()
        try:
            cur.execute("INSERT INTO users (username, password, role) VALUES (%s, %s, %s)", 
                        (username, hashed_password, role))
            self.db.connection.commit()
            return True
        except Error as e:
            self.db.connection.rollback()
            print(f"Error: {e}")
            return False
        finally:
            cur.close()




