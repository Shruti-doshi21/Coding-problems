# #problem 1: a table student that has columns
# import sqlite3

# conn = sqlite3.connect("student.db")
# cursor = conn.cursor()
# cursor.execute(""" CREATE TABLE IF NOT EXIST students (
#                student_id INTEGER,
#                name VARCHAR(50),
#                email VARCHAR(100),
#                age INTEGER))
# conn.commit()

#PROBLEM 2: CRAETE EMPLOYEE ABLE
# import sqlite3

# conn = sqlite3.connect("student.db")
# cursor  = conn.cursor
# cursor.execute (""" CREATE TABLE IF NOT EXIST Employee(
#                 emp_id INT,
#                 name VARCHAR(50)
#                 dept VARCHAR(20)
#                 salary INT))
# conn.commit()

#problem 3:insert data into employee table
# INSERT INTO Employee (emp_id, name, dept, salary)
# VALUES
# (1, 'Rahul', 'IT', 20000),
# (2, 'Satish', 'HR', 20000)

#problem 3: select all the table
# SELECT * FROM Employee WHERE salary > 45000

#problem 4: increase saalary of it dept to 10%
# UPDATE Employee SET salary = salary + (salary*0.10)
# WHERE dept = IT;

#problem 5: delete employee who belong to hr
# DELETE FROM Employee WHERE dept = HR

#problem 6: total salary, avg salary, max salary
# SELECT SUM(salary) AS 
