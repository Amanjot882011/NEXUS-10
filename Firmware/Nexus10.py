
import time
import tkinter as tk
from tkinter import ttk

import board
import adafruit_bh1750
import adafruit_bme280.basic as adafruit_bme280
import adafruit_mpu6050
from gpiozero import MotionSensor, DistanceSensor


I2C = board.I2C()

light_sensor = adafruit_bh1750.BH1750(I2C, address=0x23)

environment_sensor = adafruit_bme280.Adafruit_BME280_I2C(
    I2C,
    address=0x76
)

motion_sensor = adafruit_mpu6050.MPU6050(
    I2C,
    address=0x68
)

pir_sensor = MotionSensor(17)

distance_sensor = DistanceSensor(
    echo=24,
    trigger=23,
    max_distance=4
)


print("NEXUS-10 SENSOR DETECTION")
print("BH1750: Detected at 0x23")
print("BME280: Detected at 0x76")
print("MPU6050: Detected at 0x68")
print("PIR: GPIO 17")
print("HC-SR04: Trigger GPIO 23, Echo GPIO 24")


class NexusMonitor:

    def __init__(self, root):
        self.root = root

        self.root.title("NEXUS-10")
        self.root.geometry("800x480")
        self.root.resizable(False, False)
        self.root.configure(bg="#101722")

        self.create_interface()
        self.update_sensors()

    def create_interface(self):

        header = tk.Frame(
            self.root,
            bg="#172638",
            height=60
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="NEXUS-10",
            bg="#172638",
            fg="white",
            font=("Arial", 20, "bold")
        ).pack(side="left", padx=20, pady=10)

        self.clock = tk.Label(
            header,
            text="",
            bg="#172638",
            fg="#9db1c8",
            font=("Arial", 10)
        )

        self.clock.pack(side="right", padx=20)

        main = tk.Frame(
            self.root,
            bg="#101722"
        )

        main.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=10
        )

        self.values = {}

        sensors = [
            ("Temperature", "temperature", "°C"),
            ("Humidity", "humidity", "%"),
            ("Pressure", "pressure", "hPa"),
            ("Light Intensity", "light", "lux"),
            ("PIR Motion", "pir", ""),
            ("Distance", "distance", "cm"),
            ("Acceleration", "acceleration", "m/s²"),
            ("Gyroscope", "gyro", "rad/s")
        ]

        for index, (title, key, unit) in enumerate(sensors):

            row = index // 2
            column = index % 2

            card = tk.Frame(
                main,
                bg="#1b2b3d",
                padx=12,
                pady=8
            )

            card.grid(
                row=row,
                column=column,
                sticky="nsew",
                padx=5,
                pady=5
            )

            tk.Label(
                card,
                text=title,
                bg="#1b2b3d",
                fg="#a9bbce",
                font=("Arial", 10)
            ).pack(anchor="w")

            value = tk.Label(
                card,
                text="--",
                bg="#1b2b3d",
                fg="#72d5f5",
                font=("Arial", 15, "bold")
            )

            value.pack(anchor="w", pady=5)

            self.values[key] = value

            if unit:
                tk.Label(
                    card,
                    text=unit,
                    bg="#1b2b3d",
                    fg="#8195aa",
                    font=("Arial", 8)
                ).pack(anchor="w")

        for column in range(2):
            main.grid_columnconfigure(column, weight=1)

        for row in range(4):
            main.grid_rowconfigure(row, weight=1)

    def update_sensors(self):

        self.values["temperature"].config(
            text=f"{environment_sensor.temperature:.1f}"
        )

        self.values["humidity"].config(
            text=f"{environment_sensor.relative_humidity:.1f}"
        )

        self.values["pressure"].config(
            text=f"{environment_sensor.pressure:.1f}"
        )

        self.values["light"].config(
            text=f"{light_sensor.lux:.1f}"
        )

        self.values["pir"].config(
            text="Motion Detected"
            if pir_sensor.motion_detected
            else "No Motion"
        )

        self.values["distance"].config(
            text=f"{distance_sensor.distance * 100:.1f}"
        )

        acceleration = motion_sensor.acceleration
        gyro = motion_sensor.gyro

        self.values["acceleration"].config(
            text=(
                f"{acceleration[0]:.2f}, "
                f"{acceleration[1]:.2f}, "
                f"{acceleration[2]:.2f}"
            )
        )

        self.values["gyro"].config(
            text=(
                f"{gyro[0]:.2f}, "
                f"{gyro[1]:.2f}, "
                f"{gyro[2]:.2f}"
            )
        )

        self.clock.config(
            text=time.strftime("%d %b %Y  %H:%M:%S")
        )

        self.root.after(1000, self.update_sensors)


root = tk.Tk()

app = NexusMonitor(root)

try:
    root.mainloop()

finally:
    pir_sensor.close()
    distance_sensor.close()
    I2C.deinit()
