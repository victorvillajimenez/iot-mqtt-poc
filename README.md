# MQTT

## Purpose

MQTT (Message Queuing Telemetry Transport) PoC (Proof of Contact) of pubsub (Publisher / Subscriber) model

MQTT is a lightweight publish-subscribe messaging protocol designed for connecting devices in machine-to-machine (M2M) and Internet of Things (IoT) applications. Its publish-subscribe model allows clients to publish messages to specific "topics," which are then delivered by a central broker to any other clients that have subscribed to those topics.

Some concepts you should know:

- Broker
- Publish/Subscribe model
- Topics
- Quality of Service (QoS)
- Lightweight
- Last Will and Testament (LWT)


## Setup

### python3

Download and install the latest python at https://www.python.org/downloads/

Verify the installation, open a terminal and type:

```bash
python3 --version
```

### pip3

Open a terminal and install pip3, follow the commands at https://pip.pypa.io/en/stable/installation/

Verify the installation:

```bash
pip3 --version
```

### paho

Open a terminal and install paho

```bash
pip3 install paho-mqtt
```
