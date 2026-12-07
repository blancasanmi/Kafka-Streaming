#Write your csv producer code here
import kafka
import csv 
import time

producer = kafka.KafkaProducer(bootstrap_servers='localhost:9092')

with open('data/transactions.csv', 'r') as file:
    csv_data = list(csv.reader(file))

csv_data.pop(0) # this is to remove the header row, realized while running that that's the first message

for row in csv_data:
    producer.send('transactions_csv', str(row).encode('utf-8')) # this is from the topic name i gave it, now I realized it is a bit confusing with the same csv name
    time.sleep(1)

producer.flush() # I flush it at the enddd