# Case 4: Social Media Hashtag Analysis Using Hadoop MapReduce

## 1. Aim
To analyze social media posts using Hadoop MapReduce and count the frequency of hashtags.

## 2. Technologies Used
- **Language:** Java (`javac`, `jar`)
- **Framework:** Apache Hadoop MapReduce & HDFS (`start-dfs.sh`, `start-yarn.sh`, `hdfs`, `hadoop`)
- **Environment:** Ubuntu Terminal / WSL2

## 3. Description
This practical implements a distributed word/pattern-counting MapReduce job tailored to social media hashtags:
- **`HashtagMapper`:** Uses the regex pattern `#\w+` to extract hashtags from each line of text, normalizes them to lowercase, and emits `(hashtag, 1)`.
- **`HashtagReducer`:** Sums the counts for each hashtag key. Also configured as the **Combiner** (`job.setCombinerClass(HashtagReducer.class)`) to perform map-side local aggregation and reduce shuffle traffic.

## 4. Dataset Information
- **File:** `posts.txt`
- **Size:** 12 lines of sample social media posts containing hashtags across topics such as `#bigdata`, `#hadoop`, `#coding`, `#fun`, `#bengaluru`, `#learning`, `#mapreduce`, `#placements`, `#weekend`, `#coffee`, `#cricket`, `#fest`, and `#hdfs`.

## 5. Source Code Files
- `HashtagCount.java` — Contains `HashtagMapper`, `HashtagReducer` (used as both Combiner and Reducer), and the driver `main` method.
- `posts.txt` — Input dataset of 12 social media post lines.

## 6. Step-by-Step Execution Commands

### Step 1: Start Hadoop Services
```bash
start-dfs.sh
start-yarn.sh
hdfs dfsadmin -safemode leave
jps
```
Verify that `NameNode`, `DataNode`, and `ResourceManager` processes are running.

### Step 2: Navigate to Project Folder
```bash
mkdir -p ~/BDA/Case4
cd ~/BDA/Case4
```
*(Ensure `HashtagCount.java` and `posts.txt` are in this directory, or run directly from `Case-4-Hashtag-Analysis/`.)*

### Step 3: Inspect Sample Input Data
```bash
cat posts.txt
```

### Step 4: Compile Java Program and Create JAR
```bash
javac -classpath "$(hadoop classpath)" -d . HashtagCount.java
jar -cvf hashtag.jar *.class
```

### Step 5: Upload Input Data to HDFS
```bash
hdfs dfs -mkdir -p /hashtag/input
hdfs dfs -put -f posts.txt /hashtag/input/
hdfs dfs -ls /hashtag/input
```

### Step 6: Execute Hadoop MapReduce Job
```bash
hdfs dfs -rm -r -f /hashtag/output
hadoop jar hashtag.jar HashtagCount /hashtag/input /hashtag/output
```

### Step 7: Display Final Output
```bash
hdfs dfs -cat /hashtag/output/part-r-00000
```

## 7. Expected Output

```text
#bengaluru      3
#bigdata        6
#coding         4
#coffee         2
#cricket        2
#fest           1
#fun            5
#hadoop         4
#hdfs           1
#learning       3
#mapreduce      2
#placements     3
#weekend        4
```

## 8. Result
The Social Media Hashtag Analysis was successfully implemented using Hadoop MapReduce. The program extracted hashtags from social media posts and calculated their frequencies. A total of 13 unique hashtags were identified.

### Recommended Verification Screenshots
1. Hadoop services running (`jps`).
2. Sample input data (`cat posts.txt`).
3. Java program compilation.
4. JAR file creation.
5. Input file uploaded to HDFS.
6. Successful MapReduce job execution.
7. Final hashtag frequency output.
