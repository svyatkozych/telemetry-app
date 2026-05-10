import json
import pika
import csv
import os

AMQP_URL = "amqps://bevsbzsb:kvux7-EvEoNxz9ZcpO_2Dj8A8HM0lalC@duck.lmq.cloudamqp.com/bevsbzsb"
FILE_NAME = "telemetry_data.csv"

previous_ema = None
alpha = 0.2


def init_csv():
    if not os.path.exists(FILE_NAME) or os.stat(FILE_NAME).st_size == 0:
        with open(FILE_NAME, mode='w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Timestamp', 'CarId', 'Speed', 'EngineTemp', 'TireTemp', 'BatteryCharge', 'EMA_Tire_Trend'])

def save_to_csv(data, ema_trend):
    with open(FILE_NAME, mode='a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            data['Timestamp'],
            data['CarId'],
            data['Speed'],
            data['EngineTemp'],
            data['TireTemp'],
            data['BatteryCharge'],
            round(ema_trend, 2)
        ])


def process_telemetry(ch, method, properties, body):
    global previous_ema
    data = json.loads(body)

    current_tire_temp = data.get("TireTemp")
    if previous_ema is None:
        previous_ema = current_tire_temp
    else:
        previous_ema = (alpha * current_tire_temp) + ((1 - alpha) * previous_ema)

    save_to_csv(data, previous_ema)
    print(f"Записано дані: Speed {data['Speed']} | EMA {previous_ema:.2f}")


init_csv()
params = pika.URLParameters(AMQP_URL)
connection = pika.BlockingConnection(params)
channel = connection.channel()
channel.queue_declare(queue='telemetry_queue')
channel.basic_consume(queue='telemetry_queue', on_message_callback=process_telemetry, auto_ack=True)

print(f" Очікую дані та записую їх у {FILE_NAME}...")
channel.start_consuming()