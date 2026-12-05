# Case 5: Distributed Telecom CDR Archival & Log Analytics Platform

## 1. Aim
To archive telecom Call Detail Records (CDRs) in Hadoop HDFS and analyze dropped calls per telecom tower using a custom Hadoop MapReduce job with a `Combiner`, custom `TowerPartitioner`, and two reducer tasks.

## 2. Technologies Used
- **Language:** Java (`javac`, `jar`)
- **Framework:** Apache Hadoop HDFS & MapReduce (`start-dfs.sh`, `start-yarn.sh`, `hdfs`, `hadoop`)
- **Cluster Setup:** Single-node Hadoop setup (WSL2 / Ubuntu) with **replication factor `1`**

> **Environment Note:** While a full multi-node production architecture may describe three replicas across three DataNodes, this practical runs on a **single-node Hadoop setup with replication factor 1**, demonstrating the HDFS archival directory layout and MapReduce partitioning/aggregation logic without requiring three DataNodes.

## 3. Description
This practical implements two core stages of a telecom log analytics pipeline:
1. **HDFS Archival:** Organizes daily CDR log files into date-partitioned HDFS archive paths (`/telecom/cdr/2026/10/`).
2. **MapReduce Dropped-Call Analytics (`DropCall.java`):**
   - **`DropMapper`:** Skips the CSV header (`call_id`), splits each comma-separated line into 7 fields, filters records where `call_status` equals `DROPPED`, and emits `(tower_id, 1)`.
   - **`DropReducer`:** Aggregates total dropped calls per `tower_id`. Configured as both the **Combiner** and **Reducer**.
   - **`TowerPartitioner`:** Custom `Partitioner` distributing tower keys across **`2` reducer tasks** (`job.setNumReduceTasks(2)`) via `(key.toString().hashCode() & Integer.MAX_VALUE) % numPartitions`.

## 4. Dataset Information
- **File:** `cdr_20261001.log`
- **Format:** Comma-separated Call Detail Records with header:
  `call_id,caller,callee,tower_id,start_time,duration_sec,call_status`
- **Size:** 1 header line + 16 call records (`C0001`–`C0016`) across four towers (`TWR101`, `TWR205`, `TWR310`, `TWR411`).

## 5. Source Code Files
- `DropCall.java` — Contains `DropMapper`, `DropReducer`, `TowerPartitioner`, and the driver `main` method (`setNumReduceTasks(2)`).
- `cdr_20261001.log` — Original sample telecom CDR log dataset.

## 6. Step-by-Step Execution Commands

### Step 1: Start Hadoop
```bash
start-dfs.sh
start-yarn.sh
hdfs dfsadmin -safemode leave
jps
```

### Step 2: Navigate to Project Directory and Inspect CDR Data
```bash
mkdir -p ~/BDA/Case5
cd ~/BDA/Case5
cat cdr_20261001.log
```
*(Ensure `DropCall.java` and `cdr_20261001.log` are in this directory, or run directly from `Case-5-Telecom-CDR-Analysis/`.)*

### Step 3: Compile Java Program and Create JAR
```bash
javac -classpath "$(hadoop classpath)" -d . DropCall.java
jar -cvf telecom.jar *.class
```

### Step 4: Create HDFS Archive Directories and Upload CDR File
```bash
hdfs dfs -mkdir -p /telecom/cdr/2026/10
hdfs dfs -mkdir -p /telecom/output
hdfs dfs -put -f cdr_20261001.log /telecom/cdr/2026/10/
```
Verify upload and contents:
```bash
hdfs dfs -ls /telecom/cdr/2026/10
hdfs dfs -cat /telecom/cdr/2026/10/cdr_20261001.log
```

### Step 5: Execute MapReduce Job
```bash
hdfs dfs -rm -r -f /telecom/output/dropped_calls
hadoop jar telecom.jar DropCall /telecom/cdr/2026/10 /telecom/output/dropped_calls
```

### Step 6: Display Dropped-Call Analysis Output
```bash
hdfs dfs -cat /telecom/output/dropped_calls/part-r-*
```

### Step 7: Verify HDFS Storage
```bash
hdfs dfs -du -h /telecom/cdr/2026/10
hdfs dfs -ls -R /telecom
```

## 7. Expected Output

```text
TWR101    4
TWR310    5
```

- **`TWR101` (`4` dropped calls):** `C0001`, `C0005`, `C0008`, `C0014`
- **`TWR310` (`5` dropped calls):** `C0003`, `C0007`, `C0010`, `C0013`, `C0016`
- **`TWR205` and `TWR411`:** Zero dropped calls, so they do not appear in the output.

> **Correction Note:** The original Case 5 practical notes listed `TWR310    4` in the sample output. However, the original `cdr_20261001.log` dataset (preserved here verbatim) actually contains **5** `DROPPED` records for `TWR310` (`C0003`, `C0007`, `C0010`, `C0013`, `C0016`), so running `DropCall` on `cdr_20261001.log` produces `TWR310    5`.

## 8. Result
Successfully archived the telecom CDR dataset into HDFS (`/telecom/cdr/2026/10`) under a single-node setup (replication factor `1`), executed the `DropCall` MapReduce job across two reducer tasks using `TowerPartitioner`, verified HDFS storage, and identified the towers experiencing dropped calls (`TWR101` and `TWR310`).
