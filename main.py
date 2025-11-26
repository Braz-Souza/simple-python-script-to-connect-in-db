import sys
from config import get_db_config
from postgres_service import PostgresDB

if __name__ == "__main__":
  # usa configurações do .env via config.get_db_config()
  cfg = get_db_config()

  # exemplo de uso seguro com context manager
  with PostgresDB(**cfg) as db:
    print("Conectado?" , db.is_connected())
