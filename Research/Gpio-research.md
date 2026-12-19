# Raspberry Pi GPIO Research

## What is GPIO?

GPIO stands for General Purpose Input/Output.

The Raspberry Pi has a 40-pin GPIO header which allows it to communicate with external electronic components.

These pins can receive information from sensors and send signals to compatible devices.

For NEXUS-10, GPIO will be important because most of the planned sensors will communicate through it.

## Important GPIO Pin Types

### 1. Power Pins

The header contains 3.3V and 5V power pins.

They provide power to compatible electronic modules.

### 2. Ground Pins

Ground is used to complete an electrical circuit.

### 3. GPIO Pins

These pins can work as digital inputs or outputs.

For example, they can read a sensor signal or control an LED.

## What is I2C?

I2C is a communication protocol used by electronic components.

It mainly uses two communication lines:

- SDA – Serial Data
- SCL – Serial Clock

Multiple compatible devices can share the same I2C bus if their addresses do not conflict.

This is useful for NEXUS-10 because sensors like BME280, BH1750 and MPU6050 can use I2C.

## Raspberry Pi Voltage Safety

One important thing I found during research is that Raspberry Pi GPIO uses 3.3V logic.

The GPIO pins are NOT 5V tolerant.

Connecting a 5V signal directly to a GPIO input can permanently damage the Raspberry Pi.

So I need to check the voltage of every sensor module before making connections.

The HC-SR04 is one example where its Echo signal needs suitable level conversion.

## Why GPIO Matters in NEXUS-10

GPIO will allow the Raspberry Pi to collect information from the sensors.

Later, I want to connect this information with my Python-based NEXUS OS interface and display it on the secondary screen.

## Next Steps

- Study the Raspberry Pi pinout.
- Understand I2C connections.
- Check sensor voltage requirements.
- Prepare a proper wiring diagram before hardware testing.
