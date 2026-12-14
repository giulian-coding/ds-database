import psycopg2
from psycopg2 import sql
import toml
import os
import sys

SECRETS_FILE = ".streamlit/secrets.toml"

def load_db_config():
    """Reads database credentials from Streamlit secrets."""
    if not os.path.exists(SECRETS_FILE):
        print(f"❌ Error: '{SECRETS_FILE}' not found.")
        print("Please ensure you have created the secrets.toml file with your DB credentials.")
        sys.exit(1)

    try:
        with open(SECRETS_FILE, "r") as f:
            secrets = toml.load(f)
            return secrets["connections"]["postgresql"]
    except KeyError:
        print(f"❌ Error: Could not find [connections.postgresql] section in {SECRETS_FILE}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error reading secrets file: {e}")
        sys.exit(1)

def main():
    print("🚀 Starting Database Creation...\n")

    config = load_db_config()
    db_name = config["database"]
    print(f"🔑 Loaded credentials for user '{config['username']}' on '{config['host']}'")

    try:
        conn = psycopg2.connect(
            host=config["host"],
            port=config["port"],
            database="postgres",
            user=config["username"],
            password=config["password"]
        )
        conn.autocommit = True
    except Exception as e:
        print(f"❌ Failed to connect to server: {e}")
        sys.exit(1)

    with conn.cursor() as cur:
        cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (db_name,))
        if cur.fetchone():
            print(f"ℹ️  Database '{db_name}' already exists, nothing to do.")
        else:
            try:
                cur.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(db_name)))
                print(f"✅ Database '{db_name}' created.")
            except Exception as e:
                print(f"❌ Error creating database: {e}")
                conn.close()
                sys.exit(1)

    conn.close()
    print("\n✨ Done!")
    print("👉 Next step: python setup_db.py")

if __name__ == "__main__":
    main()