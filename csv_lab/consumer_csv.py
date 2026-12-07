# Write your csv consumer code here

import kafka

# I am already subscribing to the topic here
consumer = kafka.KafkaConsumer('transactions_csv', bootstrap_servers='localhost:9092', group_id='group')
try:
    for message in consumer:
        print(f'offset {message.offset} | {message.value.decode("utf-8")}') # I add the offset because it is what I need

except KeyboardInterrupt:  
    pass

finally:
    consumer.close()
