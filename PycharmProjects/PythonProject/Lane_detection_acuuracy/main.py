import sqlite3
import os


def create_database():
    """Creates the datalogs.db file and lateral_control_data table."""
    try:
        conn = sqlite3.connect('datalogs.db')
        c = conn.cursor()
        c.execute("""
            DROP TABLE IF EXISTS lateral_control_data;
            CREATE TABLE lateral_control_data(
                test_id INTEGER,
                test_name TEXT,
                default_lane_width REAL,
                observed_lane_width REAL,
                accuracy REAL
            )
        """)
        conn.commit()
        print("Database and table created successfully!")
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
    finally:
        if conn:
            conn.close()


def insert_data():
    """Inserts sample data into the lateral_control_data table."""
    try:
        conn = sqlite3.connect('datalogs.db')
        c = conn.cursor()
        c.execute("""
            DELETE FROM lateral_control_data;
        """)

        test_data_to_insert = [
            (1, 'Lane Keep Assist Test 001', 3.5, 3.2, 91.4),
            (2, 'Lane Keep Assist Test 002', 3.5, 3.3, 94.2),
            (3, 'Lane Keep Assist Test 003', 3.5, 3.2, 91.4)
        ]

        c.executemany("""
            INSERT INTO lateral_control_data
            VALUES (?, ?, ?, ?, ?)
            """,
                      test_data_to_insert
                      )
        conn.commit()
        print("Data inserted successfully!")
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
    finally:
        if conn:
            conn.close()


def read_data():
    """Reads all data from the lateral_control_data table."""
    conn = sqlite3.connect('datalogs.db')
    c = conn.cursor()
    c.execute("""SELECT * FROM lateral_control_data""")
    results = c.fetchall()
    conn.close()
    return results


if __name__ == '__main__':
    # Step 1: Handle database creation (only runs once)
    if not os.path.exists('datalogs.db'):
        print("Database does not exist. Creating...")
        create_database()
    else:
        print("Database already exists. Skipping creation.")

    # Step 2: Insert fresh data (runs every time)
    insert_data()

    # Step 3: Read and print the data (runs every time)
    all_test_data = read_data()
    for i in all_test_data:
        print(i)