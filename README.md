# Mini MapReduce on Amazon EMR

## Description
This project implements a WordCount MapReduce job using Hadoop Streaming
and Python on Amazon EMR.

## Technology Stack
- Amazon EMR
- Hadoop MapReduce
- HDFS
- Python (Hadoop Streaming)

## Dataset
Simple English Wikipedia text dump:
https://github.com/LGDoor/Dump-of-Simple-English-Wiki

## HDFS Preparation
```bash
hdfs dfs -mkdir -p /user/hadoop/input
hdfs dfs -put corpus.txt /user/hadoop/input/
```

## Run MapReduce Job
```bash
hadoop jar /usr/lib/hadoop-mapreduce/hadoop-streaming.jar   -input /user/hadoop/input/   -output /user/hadoop/output/   -mapper mapper.py   -reducer reducer.py   -files mapper.py,reducer.py
```

## Output
The output is stored in HDFS:
```bash
hdfs dfs -ls /user/hadoop/output/
hdfs dfs -head /user/hadoop/output/part-00000
```

## Experiment
Scaling was demonstrated by increasing the number of Task nodes
and comparing job execution time.
