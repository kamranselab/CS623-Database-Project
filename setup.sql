-- CS623 Database Project
-- Database tables, constraints and sample data

BEGIN;

CREATE TABLE Product (
    prodid CHAR(10) PRIMARY KEY,
    pname VARCHAR(50),
    price NUMERIC
);

CREATE TABLE Depot (
    depid CHAR(10) PRIMARY KEY,
    addr VARCHAR(50),
    volume INTEGER
);

CREATE TABLE Stock (
    prodid CHAR(10),
    depid CHAR(10),
    quantity INTEGER,

    PRIMARY KEY (prodid, depid),

    CONSTRAINT fk_stock_product
        FOREIGN KEY (prodid)
        REFERENCES Product(prodid)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    CONSTRAINT fk_stock_depot
        FOREIGN KEY (depid)
        REFERENCES Depot(depid)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

INSERT INTO Product VALUES
('p1', 'tape', 2.5),
('p2', 'tv', 250),
('p3', 'vcr', 80);

INSERT INTO Depot VALUES
('d1', 'New York', 9000),
('d2', 'Syracuse', 6000),
('d4', 'New York', 2000);

INSERT INTO Stock VALUES
('p1', 'd1', 1000),
('p1', 'd2', -100),
('p1', 'd4', 1200),
('p3', 'd1', 3000),
('p3', 'd4', 2000),
('p2', 'd4', 1500),
('p2', 'd1', -400),
('p2', 'd2', 2000);

COMMIT;