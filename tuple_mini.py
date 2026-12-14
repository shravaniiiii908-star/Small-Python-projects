sensor_readings = [
    ("S1", "Cold-Storage-A", 4.2, 82),
    ("S2", "Dry-Goods-B", 24.5, 45),
    ("S3", "Cold-Storage-A", 8.9, 88),
    ("S4", "Pharma-Vault", 18.0, 50),
    ("S5", "Cold-Storage-B", 6.1, 85)
]
alert_list = []
hottest = sensor_readings[0]
for sensor_id, zone, temp, humidity in sensor_readings:
    print(f"sensor id: {sensor_id}\nzone: {zone}\ntemp: {temp}\nhumidity: {humidity}")
    if "Cold-Storage" in zone and temp > 5.0:
        print("'Cold Storage' in zone\n")
        alert_list.append((sensor_id, zone, temp))
    print("-----------------------\n")
    if temp > hottest[2]:
        hottest = (sensor_id, zone, temp, humidity)
print(f"Alert List: {alert_list}")
hot_id, hot_zone, hot_temp, hot_humi = hottest
print(f"Hottest sensor: {hot_id} in {hot_zone} at {hot_temp} °C ({hot_humi} % Humidity) ")
