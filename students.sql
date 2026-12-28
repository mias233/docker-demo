CREATE TABLE departments (
    department_id INT PRIMARY KEY, -- Uniquely identifies each department.
    department_name VARCHAR(50) NOT NULL UNIQUE -- Department names must be unique.
);

INSERT INTO departments
VALUES
    (101, 'Computer Science'),
    (102, 'Commerce'),
    (103, 'Information Technology'),
    (104, 'Electronics');

SELECT * FROM departments;

CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(40) UNIQUE,
    rollnum INT,
    city VARCHAR(50) DEFAULT 'chennai',
    department_id INT,
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);

INSERT INTO students (id, name, email, rollnum, city, department_id)
VALUES
    (1, 'Yaswanth', 'yaswanth@gmail.com', 22, 'Chennai', 101),
    (2, 'Rahul', 'rahul@gmail.com', 21, 'Bangalore', 102),
    (3, 'Arun', 'arun@gmail.com', 23, 'Chennai', 101),
    (4, 'Priya', 'priya@gmail.com', 20, 'Hyderabad', 103),
    (5, 'Karthik', 'karthik@gmail.com', 24, 'Mumbai', 104),
    (6, 'Sneha', 'sneha@gmail.com', 22, 'Chennai', 102),
    (7, 'Vikram', 'vikram@gmail.com', 25, 'Bangalore', 103),
    (8, 'Divya', 'divya@gmail.com', 19, 'Delhi', 104);

SELECT name, rollnum
FROM students;

SELECT *
FROM students
WHERE rollnum > 21;

SELECT *
FROM students
ORDER BY rollnum ASC;

SELECT *
FROM students
ORDER BY rollnum DESC;

SELECT DISTINCT city
FROM students;

SELECT COUNT(*)
FROM students;

SELECT city, COUNT(*)
FROM students
GROUP BY city
HAVING COUNT(*) > 2;

SELECT *
FROM students
WHERE name LIKE 'A%';

SELECT *
FROM students
WHERE city IN ('Chennai', 'Bangalore');

SELECT *
FROM students
WHERE rollnum BETWEEN 20 AND 23;

UPDATE students
SET city = 'Pune'
WHERE id = 2;

SELECT *
FROM students
WHERE id = 2;

SELECT
    students.id,
    students.name,
    departments.department_name
FROM students
INNER JOIN departments
    ON students.department_id = departments.department_id;

ALTER TABLE students
ADD COLUMN phone VARCHAR(15);

UPDATE students
SET phone = '9876543210'
WHERE id = 1;

ALTER TABLE students
DROP COLUMN phone;
