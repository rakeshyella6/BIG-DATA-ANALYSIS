# Case 2: College Student Database Migration

## 1. Aim
To create student records in MySQL and MongoDB, perform database operations (filtering, sorting, aggregation, and index verification), and compare relational (RDBMS) and document-oriented (NoSQL) databases using the exact same six student records.

## 2. Technologies Used
- **Relational Database:** MySQL Server (`mysql`)
- **NoSQL Document Database:** MongoDB (`mongod`, `mongosh`)
- **Environment:** Ubuntu Terminal / WSL2

## 3. Description
This practical demonstrates migrating and querying a structured college student dataset between a relational database (MySQL) and a document database (MongoDB):
- **Part A (MySQL):** Creates `college_db`, defines the `student` table with `PRIMARY KEY (student_id)` and `UNIQUE (email)` constraints, inserts six student records, and executes five SQL analytical queries.
- **Part B (MongoDB):** Switches to `college_db`, recreates the `students` collection, builds unique indexes on `student_id` and `email`, inserts the same six records as JSON/BSON documents, and executes equivalent `find`, `aggregate`, `countDocuments`, and `getIndexes` operations.

## 4. Dataset Information
Both MySQL and MongoDB store the exact same six student records:

| `student_id` | `name` | `department` | `semester` | `email` | `cgpa` |
| :--- | :--- | :--- | :---: | :--- | :---: |
| `S101` | Ananya | CSE | 6 | `ananya@gmail.com` | 9.2 |
| `S102` | Rahul | ECE | 6 | `rahul@gmail.com` | 8.1 |
| `S103` | Meera | ISE | 6 | `meera@gmail.com` | 8.8 |
| `S104` | Arjun | ME | 6 | `arjun@gmail.com` | 7.5 |
| `S105` | Sneha | CSE | 6 | `sneha@gmail.com` | 7.9 |
| `S106` | Kiran | ECE | 6 | `kiran@gmail.com` | 8.3 |

## 5. Source Code Files
- `student_migration.sql` — Complete MySQL script for database/table creation, inserting six student records, and running Queries 1–5.
- `mongodb_queries.js` — MongoDB script for collection creation, unique index creation, `insertMany`, and running Queries 1–6.

## 6. Step-by-Step Execution Commands

### Part A: MySQL

1. Start MySQL and open the MySQL shell:
   ```bash
   sudo service mysql start
   sudo mysql
   ```

2. Create database and table:
   ```sql
   DROP DATABASE IF EXISTS college_db;
   CREATE DATABASE college_db;
   USE college_db;

   CREATE TABLE student (
       student_id VARCHAR(10) PRIMARY KEY,
       name VARCHAR(50),
       department VARCHAR(20),
       semester INT,
       email VARCHAR(100) UNIQUE,
       cgpa DECIMAL(3,1)
   );
   ```

3. Insert six student records:
   ```sql
   INSERT INTO student VALUES
   ('S101','Ananya','CSE',6,'ananya@gmail.com',9.2),
   ('S102','Rahul','ECE',6,'rahul@gmail.com',8.1),
   ('S103','Meera','ISE',6,'meera@gmail.com',8.8),
   ('S104','Arjun','ME',6,'arjun@gmail.com',7.5),
   ('S105','Sneha','CSE',6,'sneha@gmail.com',7.9),
   ('S106','Kiran','ECE',6,'kiran@gmail.com',8.3);
   ```
   Expected: `Query OK, 6 rows affected`

4. Execute MySQL queries:
   ```sql
   -- Query 1: Display all students
   SELECT * FROM student;

   -- Query 2: Students with CGPA >= 8.5
   SELECT name, cgpa FROM student WHERE cgpa >= 8.5;

   -- Query 3: Sort by CGPA descending
   SELECT name, department, cgpa FROM student ORDER BY cgpa DESC;

   -- Query 4: Department-wise student count
   SELECT department, COUNT(*) AS total_students FROM student GROUP BY department ORDER BY department;

   -- Query 5: Total student count
   SELECT COUNT(*) FROM student;
   ```

5. Exit MySQL:
   ```sql
   EXIT;
   ```

*(Alternatively, run the full script directly: `sudo mysql < student_migration.sql`)*

---

### Part B: MongoDB

6. Start MongoDB and open `mongosh`:
   ```bash
   sudo service mongod start
   mongosh
   ```

7. Create database, reset old data, and create the `students` collection:
   ```javascript
   use college_db
   db.dropDatabase()
   db.createCollection("students")
   ```

8. Create unique indexes:
   ```javascript
   db.students.createIndex({student_id:1},{unique:true})
   db.students.createIndex({email:1},{unique:true})
   ```

9. Insert six student records:
   ```javascript
   db.students.insertMany([
   {student_id:"S101",name:"Ananya",department:"CSE",semester:6,email:"ananya@gmail.com",cgpa:9.2},
   {student_id:"S102",name:"Rahul",department:"ECE",semester:6,email:"rahul@gmail.com",cgpa:8.1},
   {student_id:"S103",name:"Meera",department:"ISE",semester:6,email:"meera@gmail.com",cgpa:8.8},
   {student_id:"S104",name:"Arjun",department:"ME",semester:6,email:"arjun@gmail.com",cgpa:7.5},
   {student_id:"S105",name:"Sneha",department:"CSE",semester:6,email:"sneha@gmail.com",cgpa:7.9},
   {student_id:"S106",name:"Kiran",department:"ECE",semester:6,email:"kiran@gmail.com",cgpa:8.3}
   ])
   ```
   Expected: `acknowledged: true` and six inserted IDs.

10. Execute MongoDB queries:
    ```javascript
    // Query 1: Display all students
    db.students.find()

    // Query 2: Students with CGPA >= 8.5
    db.students.find({cgpa:{$gte:8.5}},{_id:0,name:1,cgpa:1})

    // Query 3: Sort by CGPA descending
    db.students.find({},{_id:0,name:1,department:1,cgpa:1}).sort({cgpa:-1})

    // Query 4: Department-wise student count
    db.students.aggregate([{$group:{_id:"$department",total_students:{$sum:1}}},{$sort:{_id:1}}])

    // Query 5: Total student count
    db.students.countDocuments()

    // Query 6: Verify indexes
    db.students.getIndexes()
    ```

*(Alternatively, execute via script file: `mongosh mongodb_queries.js`)*

## 7. Expected Output

### Department-Wise Student Count
| Department | Number of students |
| :--- | :---: |
| CSE | 2 |
| ECE | 2 |
| ISE | 1 |
| ME | 1 |
| **Total** | **6** |

### Students with `CGPA >= 8.5`
- Ananya – `9.2`
- Meera – `8.8`

### CGPA Descending Order
1. Ananya – `9.2`
2. Meera – `8.8`
3. Kiran – `8.3`
4. Rahul – `8.1`
5. Sneha – `7.9`
6. Arjun – `7.5`

### MongoDB Index Verification (`db.students.getIndexes()`)
- `_id_`
- `student_id_1` with `unique: true`
- `email_1` with `unique: true`

## 8. Result
Successfully created and queried the six student records in both MySQL (relational schema with primary/unique keys and SQL queries) and MongoDB (document collection with unique indexes, `find`, and aggregation pipeline), confirming identical analytical results across both database paradigms.
