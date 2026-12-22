
import time
import json

class NexusSensors:
    def __init__(self):
        self.i2c = None
        self.bh1750 = None
        self.bme280 = None
        self.mpu6050 = None
        self.pir = None
        self.ultrasonic = None

        self.status = {
            "BH1750": "Not connected",
            "BME280": "Not connected",
            "MPU6050": "Not connected",
            "PIR": "Not connected",
            "HC-SR04": "Not connected"
        }

        self.errors = {}

        self.setup_i2c_sensors()
        self.setup_gpio_sensors()

    def setup_i2c_sensors(self):
        try:
            import board
            self.i2c = board.I2C()
        except Exception as error:
            self.errors["I2C"] = str(error)
            return

        try:
            import adafruit_bh1750
            self.bh1750 = adafruit_bh1750.BH1750(
                self.i2c,
                address=0x23
            )
            self.status["BH1750"] = "Connected"
        except Exception as error:
            self.errors["BH1750"] = str(error)

        try:
            import adafruit_bme280.basic as adafruit_bme280
            self.bme280 = adafruit_bme280.Adafruit_BME280_I2C(
                self.i2c,
                address=0x76
            )
            self.status["BME280"] = "Connected"
        except Exception as error:
            self.errors["BME280"] = str(error)

        try:
            import adafruit_mpu6050
            self.mpu6050 = adafruit_mpu6050.MPU6050(
                self.i2c,
                address=0x68
            )
            self.status["MPU6050"] = "Connected"
        except Exception as error:
            self.errors["MPU6050"] = str(error)

    def setup_gpio_sensors(self):
        try:
            from gpiozero import MotionSensor
            self.pir = MotionSensor(17)
            self.status["PIR"] = "Connected"
        except Exception as error:
            self.errors["PIR"] = str(error)

        try:
            from gpiozero import DistanceSensor
            self.ultrasonic = DistanceSensor(
                echo=24,
                trigger=23,
                max_distance=4,
                queue_len=1
            )
            self.status["HC-SR04"] = "Connected"
        except Exception as error:
            self.errors["HC-SR04"] = str(error)

    def read_bh1750(self):
        if self.bh1750 is None:
            return None

        try:
            return round(self.bh1750.lux, 2)
        except Exception as error:
            self.errors["BH1750"] = str(error)
            return None

    def read_bme280(self):
        if self.bme280 is None:
            return {
                "temperature": None,
                "humidity": None,
                "pressure": None
            }

        try:
            return {
                "temperature": round(self.bme280.temperature, 2),
                "humidity": round(self.bme280.relative_humidity, 2),
                "pressure": round(self.bme280.pressure, 2)
            }
        except Exception as error:
            self.errors["BME280"] = str(error)
            return {
                "temperature": None,
                "humidity": None,
                "pressure": None
            }

    def read_mpu6050(self):
        if self.mpu6050 is None:
            return {
                "acceleration": None,
                "gyro": None,
                "temperature": None
            }

        try:
            acceleration = self.mpu6050.acceleration
            gyro = self.mpu6050.gyro

            return {
                "acceleration": {
                    "x": round(acceleration[0], 3),
                    "y": round(acceleration[1], 3),
                    "z": round(acceleration[2], 3)
                },
                "gyro": {
                    "x": round(gyro[0], 3),
                    "y": round(gyro[1], 3),
                    "z": round(gyro[2], 3)
                },
                "temperature": round(self.mpu6050.temperature, 2)
            }
        except Exception as error:
            self.errors["MPU6050"] = str(error)
            return {
                "acceleration": None,
                "gyro": None,
                "temperature": None
            }

    def read_pir(self):
        if self.pir is None:
            return None

        try:
            return bool(self.pir.motion_detected)
        except Exception as error:
            self.errors["PIR"] = str(error)
            return None

    def read_ultrasonic(self):
        if self.ultrasonic is None:
            return None

        try:
            distance_cm = self.ultrasonic.distance * 100
            return round(distance_cm, 2)
        except Exception as error:
            self.errors["HC-SR04"] = str(error)
            return None

    def read_all(self):
        self.errors = {}

        return {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "light_lux": self.read_bh1750(),
            "environment": self.read_bme280(),
            "motion_data": self.read_mpu6050(),
            "pir_motion": self.read_pir(),
            "distance_cm": self.read_ultrasonic(),
            "sensor_status": self.status.copy(),
            "errors": self.errors.copy()
        }

    def close(self):
        devices = [
            self.pir,
            self.ultrasonic
        ]

        for device in devices:
            if device is not None:
                try:
                    device.close()
                except Exception:
                    pass

        if self.i2c is not None:
            try:
                self.i2c.deinit()
            except Exception:
                pass


if __name__ == "__main__":
    sensors = NexusSensors()

    try:
        while True:
            data = sensors.read_all()
            print(json.dumps(data, indent=4))
            print("-" * 50)
            time.sleep(2)

    except KeyboardInterrupt:
        print("NEXUS-10 sensor system stopped.")

    finally:
        sensors.close()
        
