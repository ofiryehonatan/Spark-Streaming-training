Click the copy button on this block:

`````markdown
# Spark Streaming Training

Two exercises with Apache Kafka and Spark Structured Streaming, for the course *Introduction to Big Data*.

## Files

| File | Description |
|---|---|
| `wikimedia_streaming.ipynb` | Exercise 1: live Wikimedia edits, with two `GROUP BY` queries |
| `ev_producer.py` | Exercise 2: reads the electric cars CSV file and sends every row to Kafka |
| `electric_cars_streaming.ipynb` | Exercise 2: reads the rows from Kafka and finds the top three cities |
| `Spark Streaming training.docx` | Screenshots of the results, with descriptions |

## Exercise 1: Wikimedia

```
Wikimedia live stream -> Python producer -> Kafka (wikimedia_topic_1) -> Spark
```

The notebook sends live edits to Kafka, 100 at a time. Spark reads the topic, prints the events and counts them by user and by type.

Result for 500 events:

| Type | Count |
|---|---|
| edit | 285 |
| categorize | 174 |
| log | 29 |
| new | 12 |

The data is live, so the numbers are different in every run.

## Exercise 2: Electric cars

```
CSV file -> ev_producer.py -> Kafka (electric_cars) -> Spark
```

The producer sends all 150,482 rows to Kafka. Spark reads the topic, prints the rows and finds the three cities with the most electric cars in 2023:

| City | Electric cars |
|---|---|
| Seattle | 5,610 |
| Bellevue | 2,088 |
| Tukwila | 1,773 |

- "In 2023" means **model year 2023**, because the file has no registration date.
- The count includes battery cars and plug-in hybrids.
- Each vehicle is counted once, even if the producer runs more than once.

## How to run

Tested on Ubuntu 26.04 (WSL 2) with Java 21, Python 3.14, PySpark 4.3.0 and Docker.

1. Install the Python packages in a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install jupyter pyspark kafka-python requests sseclient
   ```

2. Start Kafka:

   ```bash
   docker run -d --name kafka -p 127.0.0.1:9092:9092 apache/kafka:latest
   ```

3. **Exercise 1:** start Jupyter with `jupyter notebook`, open `wikimedia_streaming.ipynb` and run all the cells.

4. **Exercise 2:** download the dataset from Kaggle (link below) and extract the CSV file to `~/pyspark/input/`. Send it to Kafka:

   ```bash
   python ev_producer.py
   ```

   Then open `electric_cars_streaming.ipynb` and run all the cells.

If Java is installed in a different folder, change `JAVA_HOME` in the first code cell of each notebook.

## Sources

- Exercise 1 is based on the [course example](https://github.com/ransilberman/pyspark-streaming-jupyter-tutorial/tree/main/simple_streaming_example) by Ran Silberman
- Live data: [Wikimedia recent changes stream](https://stream.wikimedia.org/v2/stream/recentchange)
- Dataset: [Electric Vehicle Population](https://www.kaggle.com/datasets/willianoliveiragibin/electric-vehicle-population) on Kaggle
`````

**To paste it on GitHub:**

1. Open your repository. If it already has a README, click `README.md`, then the **pencil icon**. If not, choose **Add file → Create new file** and name it `README.md`.
2. Delete any text already there and paste with **Ctrl+V**.
3. Click **Preview** to check that the tables look right.
4. Click **Commit changes**.

If you paste it this way, you don't need to upload `README.md` from the folder. You still need to upload the other four files.
