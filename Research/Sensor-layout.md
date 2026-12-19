# NEXUS-10 Sensor Placement Plan

## Purpose

This is my initial plan for placing the sensors inside the NEXUS-10 enclosure.

The positions are not final because I still need to measure the actual components and complete the enclosure design.

## Planned Sensor Positions

| Sensor | Planned Position | Reason |
|---|---|---|
| BME280 | Near an air opening | Needs airflow |
| BH1750 | Near an exposed area | Needs to detect surrounding light |
| MPU6050 | Fixed inside the enclosure | Should remain securely mounted |
| PIR | Front-facing area | Needs a clear detection area |
| HC-SR04 | Front or side edge | Needs an unobstructed sensing direction |

## Placement Considerations

### Airflow
The BME280 should not be placed directly beside heat-producing components.

### Light
The BH1750 should not be covered by the enclosure.

### Motion
The MPU6050 should be mounted firmly so that it does not move independently inside the case.

### Detection
The PIR and ultrasonic sensor need suitable openings in the enclosure.

## Current Status

This is only a preliminary placement plan.

I will update it after checking the dimensions of the actual sensor modules and designing the enclosure in CAD.

## Future Improvement

I also want to make a sensor dashboard in NEXUS OS where the readings from these components can be displayed together.
