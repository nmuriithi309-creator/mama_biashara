-- Mama Biashara database, built from the ERD
-- Run inside psql with:  \i schema.sql

create table users (
    id serial primary key,
    full_name varchar(100) not null,
    phone_number varchar(20) not null,
    email varchar(150) unique not null,
    password varchar(255) not null
);

create table categories (
    id serial primary key,
    name varchar(50) unique not null
);

create table businesses (
    id serial primary key,
    user_id int not null references users(id) on delete cascade,
    name varchar(100) not null,
    business_type varchar(50),
    location varchar(100),
    created_at timestamp default current_timestamp
);

create table sales (
    id serial primary key,
    business_id int not null references businesses(id) on delete cascade,
    item varchar(100) not null,
    amount numeric(12,2) not null check (amount > 0),
    payment_method varchar(10) not null check (payment_method in ('Cash', 'M-Pesa')),
    sold_on timestamp default current_timestamp
);

create table expenses (
    id serial primary key,
    business_id int not null references businesses(id) on delete cascade,
    category_id int not null references categories(id),
    amount numeric(12,2) not null check (amount > 0),
    note varchar(150),
    spent_on timestamp default current_timestamp
);

insert into categories (name) values ('Stock'), ('Rent'), ('Transport'), ('Wages'), ('Other');
