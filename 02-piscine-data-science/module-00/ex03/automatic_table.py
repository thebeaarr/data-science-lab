import glob
import os

import psycopg2
from psycopg2 import sql


DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "piscineds",
    "user": "mlakhdar",
    "password": "mysecretpassword",
}


class AutomaticTable:
    """Create one PostgreSQL table per CSV file in the customer folder."""

    def __init__(self):
        script_dir = os.path.dirname(os.path.abspath(__file__))
        self.csv_dir = os.path.join(script_dir, "..", "subject", "customer")
        self.conn = None

    def get_csv_files(self):
        """Return the sorted list of CSV paths in the customer folder."""
        pattern = os.path.join(self.csv_dir, "*.csv")
        return sorted(glob.glob(pattern))

    @staticmethod
    def table_name(csv_path):
        """'…/data_2022_oct.csv' -> 'data_2022_oct'"""
        return os.path.splitext(os.path.basename(csv_path))[0]

    def connect(self):
        """Open the connection and show who we are connected as."""
        self.conn = psycopg2.connect(**DB_CONFIG)
        with self.conn.cursor() as cur:
            cur.execute("SELECT current_user;")
            print(f"connected as: {cur.fetchone()[0]}")

    def close(self):
        """Close the connection if it is open."""
        if self.conn is not None:
            self.conn.close()

    def create_table(self, name):
        """Drop then create the table `name` with the customer columns."""
        drop = sql.SQL("DROP TABLE IF EXISTS {};").format(
            sql.Identifier(name)
        )
        create = sql.SQL("""
            CREATE TABLE {} (
                event_time   TIMESTAMPTZ,
                event_type   TEXT,
                product_id   INTEGER,
                price        NUMERIC(10, 2),
                user_id      BIGINT,
                user_session UUID
            );
        """).format(sql.Identifier(name))
        with self.conn.cursor() as cur:
            cur.execute(drop)
            cur.execute(create)
        self.conn.commit()

    def load_csv(self, name, csv_path):
        """Load csv_path into table `name` with COPY FROM STDIN."""
        copy = sql.SQL("""
            COPY {} FROM STDIN WITH (FORMAT csv, HEADER true)
        """).format(sql.Identifier(name))
        with open(csv_path) as f:
            with self.conn.cursor() as cur:
                cur.copy_expert(copy, f)
        self.conn.commit()

    def run(self):
        """Main workflow: find files, connect, create and fill each table."""
        csv_files = self.get_csv_files()
        if not csv_files:
            print(f"no CSV files found in {self.csv_dir}")
            return

        self.connect()
        try:
            for csv_path in csv_files:
                name = self.table_name(csv_path)
                print(f"found: {name}")
                self.create_table(name)
                self.load_csv(name, csv_path)
        finally:
            self.close()


def main():
    AutomaticTable().run()


if __name__ == "__main__":
    main()
