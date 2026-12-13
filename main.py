import psycopg
from getpass import getpass

def show_tables(cur):
    for table in ("product", "depot", "stock"):
        print("\n" + table.upper())
        cur.execute(f"SELECT * FROM {table} ORDER BY 1, 2")
        for row in cur.fetchall():
            print(row)


def reset_data(cur):
    cur.execute("DELETE FROM Stock")
    cur.execute("DELETE FROM Product")
    cur.execute("DELETE FROM Depot")

    cur.execute("""
        INSERT INTO Product VALUES
        ('p1', 'tape', 2.5),
        ('p2', 'tv', 250),
        ('p3', 'vcr', 80)
    """)

    cur.execute("""
        INSERT INTO Depot VALUES
        ('d1', 'New York', 9000),
        ('d2', 'Syracuse', 6000),
        ('d4', 'New York', 2000)
    """)

    cur.execute("""
        INSERT INTO Stock VALUES
        ('p1', 'd1', 1000),
        ('p1', 'd2', -100),
        ('p1', 'd4', 1200),
        ('p3', 'd1', 3000),
        ('p3', 'd4', 2000),
        ('p2', 'd4', 1500),
        ('p2', 'd1', -400),
        ('p2', 'd2', 2000)
    """)


def run_transaction(conn, choice):
    try:
        with conn.cursor() as cur:
            reset_data(cur)
            conn.commit()

            print("\nBEFORE TRANSACTION")
            show_tables(cur)

            if choice == "1":
                cur.execute("""
                    DELETE FROM Product
                    WHERE prodid = 'p1'
                """)

            elif choice == "2":
                cur.execute("""
                    DELETE FROM Depot
                    WHERE depid = 'd1'
                """)

            elif choice == "3":
                cur.execute("""
                    UPDATE Product
                    SET prodid = 'pp1'
                    WHERE prodid = 'p1'
                """)

            elif choice == "4":
                cur.execute("""
                    UPDATE Depot
                    SET depid = 'dd1'
                    WHERE depid = 'd1'
                """)

            elif choice == "5":
                cur.execute("""
                    INSERT INTO Product
                    VALUES ('p100', 'cd', 5)
                """)
                cur.execute("""
                    INSERT INTO Stock
                    VALUES ('p100', 'd2', 50)
                """)

            elif choice == "6":
                cur.execute("""
                    INSERT INTO Depot
                    VALUES ('d100', 'Chicago', 100)
                """)
                cur.execute("""
                    INSERT INTO Stock
                    VALUES ('p1', 'd100', 100)
                """)

            elif choice == "7":
                cur.execute("""
                    INSERT INTO Product
                    VALUES ('p100', 'cd', 5)
                """)
                cur.execute("""
                    INSERT INTO Stock
                    VALUES ('p100', 'invalid', 50)
                """)

            conn.commit()
            print("\nTransaction committed successfully.")

            print("\nAFTER TRANSACTION")
            show_tables(cur)
            conn.commit()

    except psycopg.Error as error:
        conn.rollback()
        print("\nTransaction failed.")
        print("Rollback completed.")
        print(error)

        with conn.cursor() as cur:
            print("\nDATA AFTER ROLLBACK")
            show_tables(cur)
        conn.commit()


def main():
    password = getpass("Enter PostgreSQL password: ")

    with psycopg.connect(
        dbname="cs623_project",
        user="postgres",
        password=password,
        host="localhost",
        port=5432
    ) as conn:

        conn.isolation_level = (
            psycopg.IsolationLevel.SERIALIZABLE
        )

        print("Database connected successfully!")

        while True:
            print("\nCS623 DATABASE PROJECT")
            print("1. Delete product p1")
            print("2. Delete depot d1")
            print("3. Update p1 to pp1")
            print("4. Update d1 to dd1")
            print("5. Add new product")
            print("6. Add new depot")
            print("7. Test rollback")
            print("0. Exit")

            choice = input("\nSelect an option: ")

            if choice == "0":
                print("Program closed.")
                break

            if choice in ("1", "2", "3", "4", "5", "6", "7"):
                run_transaction(conn, choice)
            else:
                print("Invalid option.")


if __name__ == "__main__":
    main()