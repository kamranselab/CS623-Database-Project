\# CS623 Database Project



\## Project Description



This project demonstrates database transactions using

Python and PostgreSQL. The database contains three

tables: Product, Depot, and Stock.



\## Technologies Used



\- Python 3.14

\- PostgreSQL 18

\- Psycopg 3

\- pgAdmin 4



\## Transactions



1\. Delete product p1.

2\. Delete depot d1.

3\. Change product ID p1 to pp1.

4\. Change depot ID d1 to dd1.

5\. Add product p100 and its stock record.

6\. Add depot d100 and its stock record.

7\. Test rollback using an invalid depot ID.



\## ACID Properties



\- Atomicity: Failed transactions are rolled back.

\- Consistency: Primary and foreign keys maintain

&#x20; valid relationships between tables.

\- Isolation: SERIALIZABLE isolation level is used.

\- Durability: Committed changes are saved in PostgreSQL.



\## How to Run



1\. Install Python and PostgreSQL.

2\. Create a database named cs623\_project.

3\. Execute setup.sql in the new database.

4\. Install the PostgreSQL connector:



&#x20;  python -m pip install "psycopg\[binary]"



5\. Run the Python program:



&#x20;  python main.py



6\. Enter your PostgreSQL password.

7\. Select a transaction from the menu.



\## Testing



All six transactions and the rollback test were

executed successfully. The program displays the

database records before and after each transaction.



The original sample data is restored before each

test so transactions can be demonstrated separately.



Use only the dedicated project database because

the program resets the table data before each test.



\## Project Files



\- main.py: Python application.

\- setup.sql: Database setup and sample data.

\- README.md: Project documentation.

