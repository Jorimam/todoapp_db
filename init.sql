CREATE DATABASE IF NOT EXISTS todoapp_db;

USE todoapp_db;

CREATE TABLE IF NOT EXISTS users(
    id INT PRIMARY KEY AUTO_INCREMENT NOT NULL,
    username VARCHAR(25) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL  
);

INSERT IGNORE INTO users (username, email, password) VALUES (
    "meshack", "meshack@example.com", "password"
);


CREATE TABLE IF NOT EXISTS todos(
    id INT PRIMARY KEY AUTO_INCREMENT NOT NULL,
    user_id INT,
    title VARCHAR(25) UNIQUE NOT NULL,
    description VARCHAR(100)  NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL  
    FOREIGN KEY (user_id) REFERENCES users(id)
);


INSERT IGNORE INTO todos (title, user_id, description) VALUES ( 
    "code", "1", "Python, Mysql and fastapi"
);
