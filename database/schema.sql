
CREATE DATABASE IF NOT EXISTS personal_banking_db;

USE personal_banking_db;

-- -- 1. Users Table
-- CREATE TABLE IF NOT EXISTS users (
--     user_id INT PRIMARY KEY,
--     first_name VARCHAR(100),
--     last_name VARCHAR(100),
--     email VARCHAR(150) UNIQUE,
--     username VARCHAR(100) UNIQUE,
--     password_hash VARCHAR(500),
--     city VARCHAR(100),
--     created_at DATETIME
-- );

CREATE TABLE IF NOT EXISTS users (
    user_id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    email VARCHAR(150) UNIQUE,
    username VARCHAR(100) UNIQUE,
    password_hash VARCHAR(500),
    city VARCHAR(100),
    created_at DATETIME 
);

-- 2. Accounts Table
CREATE TABLE IF NOT EXISTS accounts (
    account_id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    account_name VARCHAR(100),
    account_type VARCHAR(50),
    current_balance DECIMAL(15, 2) DEFAULT 0.00,

    FOREIGN KEY (user_id)
        REFERENCES users(user_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 3. Transactions Table
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INT PRIMARY KEY,
    user_id INT NOT NULL,
    account_id INT,
    transaction_date DATETIME,
    transaction_type VARCHAR(50),
    category VARCHAR(100),
    merchant VARCHAR(150),
    description TEXT,
    amount DECIMAL(15, 2),
    payment_method VARCHAR(50),

    FOREIGN KEY (user_id)
        REFERENCES users(user_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    FOREIGN KEY (account_id)
        REFERENCES accounts(account_id)
        ON DELETE SET NULL
        ON UPDATE CASCADE,

    INDEX idx_transaction_user (user_id),
    INDEX idx_transaction_date (transaction_date),
    INDEX idx_transaction_category (category)
);

-- 4. Budgets Table
CREATE TABLE IF NOT EXISTS budgets (
    budget_id INT PRIMARY KEY,
    user_id INT NOT NULL,
    category VARCHAR(100),
    budget_month VARCHAR(20),
    budget_amount DECIMAL(15, 2),

    FOREIGN KEY (user_id)
        REFERENCES users(user_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    INDEX idx_budget_user_month (user_id, budget_month)
);

-- 5. Bills Table
CREATE TABLE IF NOT EXISTS bills (
    bill_id INT PRIMARY KEY,
    user_id INT NOT NULL,
    bill_name VARCHAR(150),
    category VARCHAR(100),
    amount DECIMAL(15, 2),
    due_date DATE,
    recurring VARCHAR(10),
    status VARCHAR(50),

    FOREIGN KEY (user_id)
        REFERENCES users(user_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    INDEX idx_bill_user_due_date (user_id, due_date)
);

-- 6. Financial Goals Table
CREATE TABLE IF NOT EXISTS financial_goals (
    goal_id INT PRIMARY KEY,
    user_id INT NOT NULL,
    goal_name VARCHAR(150),
    target_amount DECIMAL(15, 2),
    current_amount DECIMAL(15, 2) DEFAULT 0.00,
    target_date DATE,
    status VARCHAR(50),

    FOREIGN KEY (user_id)
        REFERENCES users(user_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

