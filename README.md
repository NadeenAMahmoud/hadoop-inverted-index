# Inverted Index with Hadoop MapReduce

A small search index over public-domain books, built with Python and Hadoop Streaming. Each word is mapped to the books that contain it and how many times it appears:

```
dog --> a.txt:1, b.txt:1
```

The project builds the index and measures how the job behaves on one, two and three nodes.

## How it works

| File | Role |
|---|---|
| `src/mapper.py` | lowercases the text, strips punctuation, drops stop words, emits `word, file, 1` |
| `src/combiner.py` | adds up counts on each mapper node before the shuffle |
| `src/reducer.py` | merges the counts into one line per word |
| `src/stopwords.txt` | stop words read by the mapper |

The combiner reduces the data sent between nodes and does not change the result.

## Try it without Hadoop

```bash
cd src
mapreduce_map_input_file=book.txt python3 mapper.py < book.txt | sort | python3 combiner.py | sort | python3 reducer.py
```

## Run on a cluster

Needs Hadoop 3.x with HDFS and YARN running, and Python 3 on every node. From `src/`:

```bash
hdfs dfs -mkdir -p library
hdfs dfs -put /path/to/books/*.txt library/

hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -files mapper.py,combiner.py,reducer.py,stopwords.txt \
  -mapper "python3 mapper.py" \
  -combiner "python3 combiner.py" \
  -reducer "python3 reducer.py" \
  -input library \
  -output index

hdfs dfs -cat index/part-* | head
```

## Data

17 plain-text books from [Project Gutenberg](https://www.gutenberg.org/), 34.8 MB in total. Download any set of `.txt` books to run it.

## Results

Execution times on a virtual cluster hosted on one machine:

| Nodes | Time (s) | Speedup |
|---|---|---|
| 1 | 16.204 | 1.00 |
| 2 | 17.169 | 0.94 |
| 3 | 18.360 | 0.88 |

![Job time by cluster size](results/execution_times.png)

Adding nodes made the job slower. With 34.8 MB of input, starting JVMs, scheduling tasks and moving data between VMs costs more than the parallel work saves, and all the VMs share the same physical machine. A much larger dataset on separate machines would be needed to see a benefit.

## Testing

```bash
python3 tests/test_index.py
```

The test runs the mapper, combiner and reducer on two small documents, with and without the combiner. It does not need Hadoop. The times above come from runs on the virtual cluster and are not covered by the test.

The same scripts were also run locally on the 17 books and compared with the index saved from the cluster: all 122,592 words had the same files and counts.
