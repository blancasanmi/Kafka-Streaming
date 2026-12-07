#  Part I — Kafka Streaming with CSV Data

This lab introduces **Kafka streaming using CSV data**.
CSV rows are streamed line by line and treated as individual Kafka messages.

Kafka does not interpret CSV structure — it only stores bytes.

---

##  Objectives

By the end of this lab, you should understand:

- How CSV data is streamed into Kafka
- How Kafka handles unstructured data
- How offsets and consumer groups work
- How partitions affect ordering and parallelism

---

##  Dataset

You are given a CSV file containing transaction data.

Tasks:
- Inspect the file
- Identify potential streaming issues
- Decide how each row maps to a Kafka message

---

## Tasks

### Task 1 — Kafka Setup
- Start Kafka using Docker
- Verify the broker is running

This is done
---

### Task 2 — Topic Design
- Design a topic for CSV streaming
- Choose:
  - Topic name
  - Number of partitions
- Justify your choices

I did this by running this in my terminal : docker exec -it kafka kafka-topics --create --topic transactions_csv --bootstrap-server localhost:9092 --partitions 3 --replication-factor 1

My number of partitions is 3 and I called my topic transactions_csv because I want it to be informative with regards of what we are doin in this first task of the lab.
---

### Task 3 — CSV Producer (Python)
- Implement a Python producer that:
  - Reads the CSV file
  - Sends **one row = one message**
  - Streams rows gradually (not all at once)

---

### Task 4 — CSV Consumer (Python)
- Implement a Python consumer that:
  - Reads messages from Kafka
  - Prints raw CSV rows
  - Tracks offsets

---

### Task 5 — Offsets & Replay
- Restart consumers
- Observe replay behavior
- Change consumer groups

---

### Task 6 — Consumer Groups
- Run multiple consumers in the same group
- Observe message distribution
- Increase partitions and repeat

---

### Task 7 — Ordering Guarantees
- Verify ordering within a partition
- Break ordering using multiple partitions
- Explain observed behavior

---

## Reflection Questions

- Why does Kafka not care about CSV structure? : It only stores bytes, it does not care about the content
- What problems arise from CSV in streaming systems? :there are no column names, we dont know the types and changes in the structure of the csv can break the consumer
- Why are offsets critical? consumers can continue where they stopped 

---

##  Deliverable
Submit:
- Your Python producer and consumer
- A short explanation of observations
