# Initialize the connection manager
from databases.mysql import DatabaseConnectionManager


db_config = {
    "host": "localhost",
    "user": "root",
    "password": "170305",
    "database": "quan_ly_ban_hang",
    "pool_name": "my_pool",
    "pool_size": 10,
}
db_connection_manager = DatabaseConnectionManager(**db_config)
db_connection_manager.connect()
# conn = DatabaseConnectionManager.connector.connect(**db_config)
# cursor = conn.cursor()