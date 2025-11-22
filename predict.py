import serial
import time
import joblib
import numpy as np

model = joblib.load("Hail_model.pkl")      
scaler = joblib.load("Hail_scaler.pkl")    

arduino = serial.Serial('COM5', 9600)
time.sleep(2)   

while True:
    data = arduino.readline().decode().strip()

    try:
        
        temperature, humidity = map(float, data.split(','))
        wind_speed = 12.0          
        pressure = 1012.0          
        cloud_density = 70.0       

        
        features = np.array([[temperature, humidity, wind_speed, pressure, cloud_density]])
        features_scaled = scaler.transform(features)

        prediction = model.predict(features_scaled)[0]

        if prediction == 1:
            print("Hail expected! Sending START")
            arduino.write(b"START\n")
        else:
            print("No hail expected. Sending STOP")
            arduino.write(b"STOP\n")

    except:
        pass
