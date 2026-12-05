# Big Data Analytics Lab

A structured collection of five hands-on Big Data Analytics (BDA) practical case studies covering multi-format Python data analysis, relational-to-NoSQL database migration (MySQL & MongoDB), Hadoop Distributed File System (HDFS) storage management, and Apache Hadoop MapReduce analytics in Java.

---

## Technologies Used

| Category | Technologies |
| :--- | :--- |
| **Programming Languages** | Python 3, Java (JDK), SQL, JavaScript (`mongosh`) |
| **Big Data & Distributed Storage** | Apache Hadoop (HDFS, YARN, MapReduce) |
| **Databases** | MySQL, MongoDB |
| **Data Formats** | CSV, JSON, Plain Text (`.txt`), Telecom CDR Log (`.log`) |
| **Environment** | Ubuntu / WSL2 Linux |

---

## Overview of Case Studies

| Case | Title | Technologies | Key Highlights | Folder |
| :---: | :--- | :--- | :--- | :--- |
| **1** | Shopping Data Analysis | Python, CSV, JSON, TXT | Multi-format ingestion & summary metrics *(reconstructed source & datasets)* | [`Case-1-Shopping-Data-Analysis`](./Case-1-Shopping-Data-Analysis/README.md) |
| **2** | College Student Database Migration | MySQL, MongoDB | Schema creation, unique indexing, CRUD, filtering, sorting & aggregation | [`Case-2-Database-Migration`](./Case-2-Database-Migration/README.md) |
| **3** | University Assignment Storage Using HDFS | Hadoop HDFS | Directory hierarchy, upload, inspection, storage check, move, rename, download & delete | [`Case-3-HDFS-Assignment-Storage`](./Case-3-HDFS-Assignment-Storage/README.md) |
| **4** | Social Media Hashtag Analysis | Java, Hadoop MapReduce | Regex hashtag extraction (`HashtagMapper`), combiner & frequency aggregation (`HashtagReducer`) | [`Case-4-Hashtag-Analysis`](./Case-4-Hashtag-Analysis/README.md) |
| **5** | Distributed Telecom CDR Archival & Log Analytics Platform | Java, Hadoop HDFS, MapReduce | CDR archival in HDFS, `DropMapper`, `DropReducer`, custom `TowerPartitioner`, 2 reducers | [`Case-5-Telecom-CDR-Analysis`](./Case-5-Telecom-CDR-Analysis/README.md) |

> **Provenance & Reconstruction Note:** Cases 2–5 preserve the exact datasets, SQL/MongoDB commands, HDFS workflows, and Java MapReduce implementations from the BDA practical reference materials. For Case 1, only the expected output metrics and filenames were present in the reference text; therefore `shopping_data.py`, `customers.csv`, `transactions.json`, and `reviews.txt` are **reconstructed** implementations clearly marked in their headers and Case 1 README.

---

## Repository Folder Structure

```text
Big-Data-Analytics-Lab/
│
├── README.md
├── .gitignore
│
├── Case-1-Shopping-Data-Analysis/
│   ├── shopping_data.py          # Reconstructed Python analysis script
│   ├── customers.csv             # Reconstructed customer records (6 rows)
│   ├── transactions.json         # Reconstructed transactions (4 records)
│   ├── reviews.txt               # Reconstructed customer reviews (5 lines)
│   └── README.md
│
├── Case-2-Database-Migration/
│   ├── student_migration.sql     # MySQL DDL, inserts, and analytical queries
│   ├── mongodb_queries.js        # MongoDB collection, unique indexes, inserts, queries
│   └── README.md
│
├── Case-3-HDFS-Assignment-Storage/
│   ├── assignments/
│   │   ├── cse/os_assignment2.txt
│   │   ├── ece/vlsi_assignment1.txt
│   │   ├── ise/dbms_assignment.txt
│   │   ├── mech/mechanical_assignment.txt
│   │   └── civil/civil_assignment.txt
│   └── README.md
│
├── Case-4-Hashtag-Analysis/
│   ├── HashtagCount.java         # MapReduce hashtag counter with Combiner
│   ├── posts.txt                 # Sample social media posts (12 lines)
│   └── README.md
│
└── Case-5-Telecom-CDR-Analysis/
    ├── DropCall.java             # MapReduce dropped-call analyzer with TowerPartitioner
    ├── cdr_20261001.log          # Sample telecom CDR dataset (16 records + header)
    └── README.md
```

---

## Prerequisites & Installation

Each practical is designed for an Ubuntu (or WSL2) environment with the corresponding tools installed:

- **Case 1:** Python 3.x (`python3 --version`)
- **Case 2:** MySQL Server (`mysql`) and MongoDB (`mongod`, `mongosh`)
- **Cases 3–5:** Java JDK 8+ (`javac`, `java`) and Apache Hadoop (`hdfs`, `hadoop`, `start-dfs.sh`, `start-yarn.sh`) configured in single-node pseudo-distributed mode (replication factor `1`).

---

## Quick Execution Guide

### Case 1: Shopping Data Analysis
```bash
cd Case-1-Shopping-Data-Analysis
python3 shopping_data.py
```

### Case 2: College Student Database Migration
```bash
# Part A: MySQL
sudo service mysql start
sudo mysql < Case-2-Database-Migration/student_migration.sql

# Part B: MongoDB
sudo service mongod start
mongosh Case-2-Database-Migration/mongodb_queries.js
```

### Case 3: University Assignment Storage Using HDFS
```bash
start-dfs.sh
hdfs dfsadmin -safemode leave
# Follow the HDFS commands in Case-3-HDFS-Assignment-Storage/README.md
```

### Case 4: Social Media Hashtag Analysis
```bash
cd Case-4-Hashtag-Analysis
start-dfs.sh && start-yarn.sh && hdfs dfsadmin -safemode leave
javac -classpath "$(hadoop classpath)" -d . HashtagCount.java
jar -cvf hashtag.jar *.class
hdfs dfs -mkdir -p /hashtag/input
hdfs dfs -put -f posts.txt /hashtag/input/
hdfs dfs -rm -r -f /hashtag/output
hadoop jar hashtag.jar HashtagCount /hashtag/input /hashtag/output
hdfs dfs -cat /hashtag/output/part-r-00000
```

### Case 5: Distributed Telecom CDR Archival & Log Analytics Platform
```bash
cd Case-5-Telecom-CDR-Analysis
start-dfs.sh && start-yarn.sh && hdfs dfsadmin -safemode leave
javac -classpath "$(hadoop classpath)" -d . DropCall.java
jar -cvf telecom.jar *.class
hdfs dfs -mkdir -p /telecom/cdr/2026/10 /telecom/output
hdfs dfs -put -f cdr_20261001.log /telecom/cdr/2026/10/
hdfs dfs -rm -r -f /telecom/output/dropped_calls
hadoop jar telecom.jar DropCall /telecom/cdr/2026/10 /telecom/output/dropped_calls
hdfs dfs -cat /telecom/output/dropped_calls/part-r-*
```

---

## Expected Outcomes Summary

- **Case 1:** Correctly computes `6` customers, `4` transactions (`3` successful), `₹10,295` total revenue, and `5` reviews (`4` positive, `1` negative).
- **Case 2:** Migrates and queries identical `6` student records across MySQL and MongoDB with enforced unique constraints on `student_id` and `email`.
- **Case 3:** Demonstrates end-to-end HDFS lifecycle management across department folders and `/university/archive`.
- **Case 4:** Extracts and counts `13` unique hashtags from social media posts via MapReduce with a Combiner.
- **Case 5:** Archives CDR logs in HDFS (single-node replication factor `1`) and aggregates dropped calls per tower across `2` reducer tasks using a custom `TowerPartitioner`.

---

## Author

- **Name:** `<Your Name>`
- **GitHub:** `https://github.com/<your-username>`
- **Email:** `<your-email@example.com>`
