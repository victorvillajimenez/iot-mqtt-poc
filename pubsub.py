import paho.mqtt.client as mqtt
import threading

HOST = ''
PORT = 8883
USERNAME = ''
PASSWORD = ''
TOPIC = 'acme/team35/arm1'

def on_connect (client, userdata, flags, rc):
  if rc == 0:
    print("Connected to HiveMQ Cloud!")
    client.subscribe(TOPIC)
    print(f"Subscribed to topic: {TOPIC}")
  else:
    print(f"Connection failed with code {rc}")

def on_message(client, userdata, msg):
  print(f"\nMessage received on '{msg.topic}': {msg.payload.decode()}")
  print("Type a message to send (or 'exit' to quit): ", end="", flush=True)


client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)
client.tls_set()
client.on_connect = on_connect
client.on_message = on_message

client.connect(HOST, PORT)

threading.Thread(target=client.loop_forever, daemon=True).start()

print("Type a message to send (or 'exit' to quit): ")
while True:
  msg = input()
  if msg.lower() == 'exit':
    break
  client.publish(TOPIC, msg)
  print("Message sent! Waiting for it to come back...")
  
client.disconnect()
print("Disconnected")
