import mysql.connector
from mysql.connector import Error
from databases.mysql import DatabaseConnectionManager
from flask import Flask, jsonify
from werkzeug.security import generate_password_hash, check_password_hash


class AuthDao:
    def __init__(self):
        self.db_connection_manager = DatabaseConnectionManager.get_instance()
        self.db = self.db_connection_manager 
        
    def register_user(self, username, password, role='user'):
        hashed_password = generate_password_hash(password)
        cur = self.db.connection.cursor()
        cur.execute("INSERT INTO users (username, password, role) VALUES (%s, %s, %s)", 
                    (username, hashed_password, role))
        self.db.connection.commit()
        cur.close()

    def check_credentials(self, username, password):
        cur = self.db.connection.cursor()
        cur.execute("SELECT id, password, role FROM users WHERE username = %s", (username,))
        user = cur.fetchone()
        cur.close()

        if user and check_password_hash(user[1], password):
            return {'id': user[0], 'role': user[2]}
        return None


