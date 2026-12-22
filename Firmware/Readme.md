### Firmware

The NEXUS-10 firmware is developed in Python for the Raspberry Pi 3 Model B running Raspberry Pi OS 32-bit. It provides a basic Tkinter-based graphical interface for live sensor monitoring and system interaction.
The firmware integrates five sensors: BH1750 for light intensity, BME280 for temperature, humidity and pressure, MPU6050 for motion and acceleration, PIR for motion detection, and HC-SR04 for distance measurement.
The `nexus10.py` file handles sensor communication and dashboard updates. The `setup.sh` script installs the required dependencies, enables I²C communication and configures the HDMI display resolution.
The firmware is currently a design-stage implementation and requires physical hardware testing.
