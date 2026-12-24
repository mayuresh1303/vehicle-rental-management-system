import sqlite3
from pathlib import Path
DB_PATH=Path(__file__).with_name('vehicle_rental.db')
def get_db():
 d=sqlite3.connect(DB_PATH); d.row_factory=sqlite3.Row; d.execute('pragma foreign_keys=on'); return d
def init_db():
 d=get_db(); d.executescript("create table if not exists vehicles(id integer primary key,name text,category text,plate text unique,daily_rate real,status text default 'Available'); create table if not exists customers(id integer primary key,name text,phone text,email text); create table if not exists rentals(id integer primary key,vehicle_id integer references vehicles(id),customer_id integer references customers(id),start_date text,end_date text,total_amount real,status text default 'Active');")
 if not d.execute('select count(*) from vehicles').fetchone()[0]: d.executemany('insert into vehicles(name,category,plate,daily_rate) values(?,?,?,?)',[('Swift Dzire','Sedan','MH12AB1234',1800),('Hyundai Creta','SUV','MH12CD5678',2800),('Honda Activa','Scooter','MH12EF9012',500),('Royal Enfield Classic','Bike','MH12GH3456',900)])
 if not d.execute('select count(*) from customers').fetchone()[0]: d.executemany('insert into customers(name,phone,email) values(?,?,?)',[('Aarav Patil','9000000001','aarav@example.com'),('Neha Joshi','9000000002','neha@example.com')])
 d.commit(); d.close()
