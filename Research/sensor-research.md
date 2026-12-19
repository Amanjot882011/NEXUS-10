# NEXUS-10 Sensor Research

## Introduction

For my NEXUS-10 cyberdeck, I am planning to use different sensors to make it more useful than a normal portable computer.

The main idea is to monitor the surrounding environment and show useful information on the secondary touchscreen.

I researched five sensors for this purpose.

---

## 1. BME280 – Environmental Sensor

The BME280 is a sensor which can measure three things:

- Temperature
- Humidity
- Atmospheric pressure

I am planning to use it for an environmental monitoring section in NEXUS OS.

The readings can be displayed on the 5-inch touchscreen as a small dashboard.

**Communication:** I2C or SPI

**Important point:** It should be placed somewhere with proper airflow so that it can measure the surrounding air.

---

## 2. BH1750 – Light Sensor

The BH1750 is a digital light sensor.

It measures the intensity of light in lux.

I want to use this sensor to monitor the brightness of the surroundings.

Possible use:
- Display current light intensity.
- Show whether the surroundings are bright or dark.
- Use the readings for future automatic screen brightness features.

**Communication:** I2C

---

## 3. MPU6050 – Motion Sensor

The MPU6050 combines an accelerometer and a gyroscope.

It can detect movement, acceleration and changes in orientation.

I am considering using it for:

- Detecting the tilt of the cyberdeck.
- Showing device movement.
- Creating a motion information panel.

**Communication:** I2C

---

## 4. PIR – Motion Detection Sensor

A PIR sensor detects changes in infrared radiation, which can help detect movement of people nearby.

I am planning to use it for a basic presence detection feature.

Possible use:
- Detect movement near the device.
- Show a presence notification.
- Experiment with display wake-up features.

The sensor will need to be positioned so that its detection area is not blocked by the enclosure.

---

## 5. HC-SR04 – Ultrasonic Distance Sensor

The HC-SR04 uses ultrasonic sound waves to estimate distance.

I am considering adding it to NEXUS-10 as an experimental distance monitoring feature.

Possible use:
- Display approximate distance from an object.
- Experiment with distance-based notifications.

**Important:** The HC-SR04 echo output can be 5V. Raspberry Pi GPIO is not 5V tolerant, so proper level conversion is required before connecting it.

---

## Initial Conclusion

These five sensors can add different types of environmental and motion information to NEXUS-10.

I still need to check the exact specifications of the breakout boards before purchasing them, because different modules can have different voltage requirements.

The next step is to plan their physical positions inside the enclosure and later test them individually.
