# Case 3: University Assignment Storage Using HDFS

## 1. Aim
To store, organize, inspect, move, rename, download, and manage university department assignment files using the Hadoop Distributed File System (HDFS).

## 2. Technologies Used
- **Distributed File System:** Apache Hadoop HDFS (`hdfs dfs`, `hdfs dfsadmin`, `start-dfs.sh`)
- **JVM Diagnostics:** `jps`
- **Environment:** Ubuntu Terminal / WSL2

## 3. Description
This practical demonstrates core HDFS file system operations in a single-node Hadoop environment:
- Starting HDFS daemons (`NameNode`, `DataNode`, `SecondaryNameNode`) and leaving safe mode.
- Creating a structured `/university/assignments/{CSE,ECE,ISE,Mechanical,Civil}` and `/university/archive` namespace in HDFS.
- Uploading department assignment files from the local filesystem into HDFS.
- Inspecting directory trees (`-ls -R`), viewing file contents (`-cat`), and checking disk usage (`-du -h`).
- Moving files to an archive directory (`-mv`), renaming files (`-mv`), downloading files back to local storage (`-get`), and removing files (`-rm`) and directories (`-rm -r`).

## 4. Dataset Information
Five department sample assignment files stored under `assignments/`:

| Local Path | Content |
| :--- | :--- |
| `assignments/cse/os_assignment2.txt` | `Operating Systems Assignment 2` |
| `assignments/ece/vlsi_assignment1.txt` | `VLSI Assignment 1` |
| `assignments/ise/dbms_assignment.txt` | `Database Management Assignment` |
| `assignments/mech/mechanical_assignment.txt` | `Mechanical Engineering Assignment` |
| `assignments/civil/civil_assignment.txt` | `Civil Engineering Assignment` |

## 5. Source Code Files
- `assignments/cse/os_assignment2.txt`
- `assignments/ece/vlsi_assignment1.txt`
- `assignments/ise/dbms_assignment.txt`
- `assignments/mech/mechanical_assignment.txt`
- `assignments/civil/civil_assignment.txt`

## 6. Step-by-Step Execution Commands

### Step 1: Start Hadoop
```bash
start-dfs.sh
```
Check running Java processes:
```bash
jps
```
You should see `NameNode`, `DataNode`, and `SecondaryNameNode`.

### Step 2: Exit Safe Mode
```bash
hdfs dfsadmin -safemode leave
```

### Step 3: Remove Previous HDFS Data
```bash
hdfs dfs -rm -r -f /university
```

### Step 4: Create Local Assignment Folders
```bash
mkdir -p ~/assignments/{cse,ece,ise,mech,civil}
```

### Step 5: Create Sample Assignment Files
```bash
echo "Operating Systems Assignment 2" > ~/assignments/cse/os_assignment2.txt
echo "VLSI Assignment 1" > ~/assignments/ece/vlsi_assignment1.txt
echo "Database Management Assignment" > ~/assignments/ise/dbms_assignment.txt
echo "Mechanical Engineering Assignment" > ~/assignments/mech/mechanical_assignment.txt
echo "Civil Engineering Assignment" > ~/assignments/civil/civil_assignment.txt
```
*(Or copy the `assignments/` directory from this folder into `~/assignments`.)*

### Step 6: Create HDFS Directories
```bash
hdfs dfs -mkdir -p /university/assignments/{CSE,ECE,ISE,Mechanical,Civil}
hdfs dfs -mkdir -p /university/archive
```

### Step 7: Upload Assignment Files
```bash
hdfs dfs -put ~/assignments/cse/* /university/assignments/CSE/
hdfs dfs -put ~/assignments/ece/* /university/assignments/ECE/
hdfs dfs -put ~/assignments/ise/* /university/assignments/ISE/
hdfs dfs -put ~/assignments/mech/* /university/assignments/Mechanical/
hdfs dfs -put ~/assignments/civil/* /university/assignments/Civil/
```

### Step 8: Display All Files
```bash
hdfs dfs -ls -R /university
```

### Step 9: Display File Contents
```bash
hdfs dfs -cat /university/assignments/CSE/os_assignment2.txt
```

### Step 10: Check Storage Usage
```bash
hdfs dfs -du -h /university/assignments
```

### Step 11: Move CSE Assignment to Archive
```bash
hdfs dfs -mv /university/assignments/CSE/os_assignment2.txt /university/archive/
hdfs dfs -ls /university/archive
```

### Step 12: Rename ECE Assignment
```bash
hdfs dfs -mv /university/assignments/ECE/vlsi_assignment1.txt /university/assignments/ECE/vlsi_lab_assignment1.txt
hdfs dfs -ls /university/assignments/ECE
```

### Step 13: Download File from HDFS
```bash
rm -f ~/os_assignment2.txt
hdfs dfs -get /university/archive/os_assignment2.txt ~/os_assignment2.txt
ls -l ~/os_assignment2.txt
```

### Step 14: Delete Civil Assignment
```bash
hdfs dfs -rm /university/assignments/Civil/civil_assignment.txt
```

### Step 15: Delete Mechanical Directory
```bash
hdfs dfs -rm -r /university/assignments/Mechanical
```

### Step 16: Final Verification
```bash
hdfs dfs -ls -R /university
```

## 7. Expected Output

```text
/university/archive/os_assignment2.txt

/university/assignments/CSE

/university/assignments/ECE/vlsi_lab_assignment1.txt

/university/assignments/ISE/dbms_assignment.txt

/university/assignments/Civil
```

## 8. Result
Successfully created HDFS directories, uploaded assignment files, displayed file contents, checked storage usage, moved and renamed files, downloaded files, and deleted files and directories using Hadoop Distributed File System.
