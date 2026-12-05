// Case 2: College Student Database Migration (Part B: MongoDB)
// Note: In an interactive mongosh session, you can run `use college_db`.
// Using `db.getSiblingDB("college_db")` allows executing this script directly via `mongosh mongodb_queries.js`.

// Step 7: Select database, clear old records, and create collection
db = db.getSiblingDB("college_db");
db.dropDatabase();
db.createCollection("students");

// Step 8: Create unique indexes
db.students.createIndex({student_id: 1}, {unique: true});
db.students.createIndex({email: 1}, {unique: true});

// Step 9: Insert six student records
db.students.insertMany([
  {student_id: "S101", name: "Ananya", department: "CSE", semester: 6, email: "ananya@gmail.com", cgpa: 9.2},
  {student_id: "S102", name: "Rahul", department: "ECE", semester: 6, email: "rahul@gmail.com", cgpa: 8.1},
  {student_id: "S103", name: "Meera", department: "ISE", semester: 6, email: "meera@gmail.com", cgpa: 8.8},
  {student_id: "S104", name: "Arjun", department: "ME", semester: 6, email: "arjun@gmail.com", cgpa: 7.5},
  {student_id: "S105", name: "Sneha", department: "CSE", semester: 6, email: "sneha@gmail.com", cgpa: 7.9},
  {student_id: "S106", name: "Kiran", department: "ECE", semester: 6, email: "kiran@gmail.com", cgpa: 8.3}
]);

// Step 10: Execute MongoDB queries

// Query 1: Display all students
db.students.find();

// Query 2: Students with CGPA >= 8.5
db.students.find({cgpa: {$gte: 8.5}}, {_id: 0, name: 1, cgpa: 1});

// Query 3: Sort by CGPA descending
db.students.find({}, {_id: 0, name: 1, department: 1, cgpa: 1}).sort({cgpa: -1});

// Query 4: Department-wise student count
db.students.aggregate([
  {$group: {_id: "$department", total_students: {$sum: 1}}},
  {$sort: {_id: 1}}
]);

// Query 5: Total student count
db.students.countDocuments();

// Query 6: Verify indexes
db.students.getIndexes();
