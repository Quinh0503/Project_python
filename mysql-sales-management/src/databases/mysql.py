from mysql.connector import pooling, Error


class DatabaseConnectionManager:
    _instance = None
    def __init__(self, host, user, password, database, pool_name="my_pool", pool_size=5):
        if DatabaseConnectionManager._instance is not None:
            raise Exception("This class is a singleton!")
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.pool_name = pool_name
        self.pool_size = pool_size
        self.connection_pool = None
        DatabaseConnectionManager._instance = self
        
    @staticmethod
    def get_instance():
        return DatabaseConnectionManager._instance

    def connect(self):
        try:
            # Create a connection pool
            self.connection_pool = pooling.MySQLConnectionPool(
                pool_name=self.pool_name,
                pool_size=self.pool_size,
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            print(f"Connection pool created with pool size {self.pool_size}")
        except Error as e:
            print(f"Error creating connection pool: {e}")
    
    def get_connection(self):
        """Get a connection from the pool"""
        try:
            connection = self.connection_pool.get_connection()
            if connection.is_connected():
                return connection
            else:
                print("Failed to obtain a connection from the pool")
                return None
        except Error as e:
            print(f"Error getting connection from pool: {e}")
            return None

    def close(self, connection):
        """Return connection to the pool"""
        if connection:
            connection.close()