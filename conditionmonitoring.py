import time
import random
import paho.mqtt.client as mqtt



BROKER = "localhost"
PORT = 1883



M1_BASE = "factory/machine1"

M1_TEMP = f"{M1_BASE}/temperature"
M1_VIB = f"{M1_BASE}/vibration"
M1_RPM = f"{M1_BASE}/rpm"
M1_CURRENT = f"{M1_BASE}/current"
M1_VOLTAGE = f"{M1_BASE}/voltage"



M2_BASE = "factory/machine2"

M2_TEMP = f"{M2_BASE}/temperature"
M2_VIB = f"{M2_BASE}/vibration"
M2_RPM = f"{M2_BASE}/rpm"
M2_CURRENT = f"{M2_BASE}/current"
M2_VOLTAGE = f"{M2_BASE}/voltage"



client = mqtt.Client(client_id="factory_publisher")


client.connect(BROKER, PORT, 60)


client.loop_start()

print("Connected to MQTT Broker")
print("--------------------------------")



modes = ["IDLE", "RUNNING", "OVERLOAD", "FAULT"]


m1_mode = random.choice(modes)
m2_mode = random.choice(modes)

# Timers
m1_timer = 0
m2_timer = 0



while True:

    if m1_timer <= 0:

        m1_mode = random.choice(modes)
        m1_timer = 10     # 10 cycles × 2 sec = 20 sec

    m1_timer -= 1

    if m1_mode == "IDLE":

        m1_rpm = random.randint(0, 50)
        m1_temperature = round(random.uniform(30, 40), 2)
        m1_vibration = round(random.uniform(0.1, 1.0), 2)
        m1_current = round(random.uniform(0.2, 1.0), 2)

    elif m1_mode == "RUNNING":

        m1_rpm = random.randint(1000, 1500)
        m1_temperature = round(random.uniform(60, 80), 2)
        m1_vibration = round(random.uniform(1.5, 3.5), 2)
        m1_current = round(random.uniform(4, 6), 2)

    elif m1_mode == "OVERLOAD":

        m1_rpm = random.randint(1600, 1900)
        m1_temperature = round(random.uniform(85, 95), 2)
        m1_vibration = round(random.uniform(3, 5), 2)
        m1_current = round(random.uniform(8, 10), 2)

    elif m1_mode == "FAULT":

        m1_rpm = random.randint(1200, 1700)
        m1_temperature = round(random.uniform(95, 110), 2)
        m1_vibration = round(random.uniform(5, 8), 2)
        m1_current = round(random.uniform(7, 10), 2)

    m1_voltage = round(230 + random.uniform(-5, 5), 2)



    if m2_timer <= 0:

        m2_mode = random.choice(modes)
        m2_timer = 10

    m2_timer -= 1

  
    if m2_mode == "IDLE":

        m2_rpm = random.randint(0, 50)
        m2_temperature = round(random.uniform(30, 40), 2)
        m2_vibration = round(random.uniform(0.1, 1.0), 2)
        m2_current = round(random.uniform(0.2, 1.0), 2)

    elif m2_mode == "RUNNING":

        m2_rpm = random.randint(900, 1400)
        m2_temperature = round(random.uniform(55, 75), 2)
        m2_vibration = round(random.uniform(1.5, 3.5), 2)
        m2_current = round(random.uniform(4, 6), 2)

    elif m2_mode == "OVERLOAD":

        m2_rpm = random.randint(1500, 1850)
        m2_temperature = round(random.uniform(80, 95), 2)
        m2_vibration = round(random.uniform(3, 5), 2)
        m2_current = round(random.uniform(8, 10), 2)

    elif m2_mode == "FAULT":

        m2_rpm = random.randint(1200, 1700)
        m2_temperature = round(random.uniform(95, 110), 2)
        m2_vibration = round(random.uniform(5, 8), 2)
        m2_current = round(random.uniform(7, 10), 2)

    m2_voltage = round(230 + random.uniform(-5, 5), 2)


  
    client.publish(M1_TEMP, m1_temperature, qos=1)
    client.publish(M1_VIB, m1_vibration, qos=1)
    client.publish(M1_RPM, m1_rpm, qos=1)
    client.publish(M1_CURRENT, m1_current, qos=1)
    client.publish(M1_VOLTAGE, m1_voltage, qos=1)

    
    client.publish(M2_TEMP, m2_temperature, qos=1)
    client.publish(M2_VIB, m2_vibration, qos=1)
    client.publish(M2_RPM, m2_rpm, qos=1)
    client.publish(M2_CURRENT, m2_current, qos=1)
    client.publish(M2_VOLTAGE, m2_voltage, qos=1)

    print("\n=========== MACHINE 1 ===========")
    print(f"MODE        : {m1_mode}")
    print(f"Temperature : {m1_temperature} °C")
    print(f"Vibration   : {m1_vibration}")
    print(f"RPM         : {m1_rpm}")
    print(f"Current     : {m1_current} A")
    print(f"Voltage     : {m1_voltage} V")

    print("\n=========== MACHINE 2 ===========")
    print(f"MODE        : {m2_mode}")
    print(f"Temperature : {m2_temperature} °C")
    print(f"Vibration   : {m2_vibration}")
    print(f"RPM         : {m2_rpm}")
    print(f"Current     : {m2_current} A")
    print(f"Voltage     : {m2_voltage} V")

    print("\n--------------------------------")

    
    time.sleep(2)