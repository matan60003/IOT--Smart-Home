import socket

# 0 - local/other, 1 - open HiveMQ - broker.hivemq.com
nb = 1 

# הגדרה ישירה של השרתים כדי למנוע קריסות 
brokers = ['test.mosquitto.org', 'broker.hivemq.com']
ports = ['1883', '1883']
usernames = ['', ''] 
passwords = ['', ''] 

broker_ip = brokers[nb]
port = ports[nb]
username = usernames[nb]
password = passwords[nb]
conn_time = 0 

mzs = ['matzi/', '']
sub_topics = [mzs[nb] + '#', '#']
pub_topics = [mzs[nb] + 'test', 'test']

broker_port = ports[nb]
sub_topic = sub_topics[nb]
pub_topic = pub_topics[nb]