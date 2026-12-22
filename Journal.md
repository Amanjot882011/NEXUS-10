---
title: "Nexus-10"
github: "https://github.com/Amanjot882011/NEXUS-10/"
description: "NEXUS-10 is a Raspberry Pi 3b based portable cyberdeck featuring dual displays, a touchscreen control panel, multiple sensors, audio, integrated portable power and a custom 3D-printed enclosure."
created_at: "2026-12-17"
---

# June 8th: Research 


## 1. Introduction

I am planning to make a portable computer named NEXUS-10. It is based on Raspberry Pi 4 Model B (8GB). My idea is to make a cyberdeck with two displays, multiple sensors, audio system and a custom 3D printed body.

I want to make it different from a normal computer. The smaller touchscreen will work as a virtual keyboard, touchpad and control panel. There will be no built-in physical keyboard or mouse.

I started researching different hardware components, their uses, compatibility and fabrication methods using my mobile phone.

## 2. Main Computer – Raspberry Pi 4B

I researched Raspberry Pi 4 Model B and its specifications.

I selected the 8GB version because I want enough memory for running the operating system, Python programs and my custom interface.

Some important features:
- 8GB RAM
- USB ports
- Wi-Fi and Bluetooth
- 40-pin GPIO header
- Two micro-HDMI display outputs
- Ethernet connectivity

The two display outputs are useful for my dual-screen design.

## 3. Display System

I am planning to use two displays.

**Main Display:**
- 10-inch HDMI display.
- Used for the main desktop and applications.
- It does not need touchscreen functionality.

**Secondary Display:**
- 5-inch capacitive touchscreen.
- Used as a control panel.
- Virtual QWERTY keyboard.
- Virtual mouse or trackpad.
- Sensor information.
- System shortcuts and controls.

I need to check the exact dimensions and power requirements before making the enclosure.

## 4. Sensor Research

I selected seven sensor functions for NEXUS-10.

**1. BME280 Sensor**

Measures temperature, humidity and atmospheric pressure.

**2. BH1750 Sensor**

Measures the surrounding light intensity.

**3. MPU6050 Sensor**

Detects movement, tilt and acceleration.

**4. PIR Sensor**

Detects nearby movement.

**5. HC-SR04 Ultrasonic Sensor**

Measures approximate distance from nearby objects. Its signal voltage needs proper level conversion before connecting to Raspberry Pi GPIO.

**6. Reed Switch**

Used to detect whether the cyberdeck lid is open or closed.

**7. USB Microphone**

Can be used to monitor approximate surrounding sound levels through software.

## 5. Audio System

I am planning to include:
- Two small stereo speakers.
- A suitable audio amplifier.
- USB microphone.

The speakers will provide system sounds and audio output. The microphone can be used for voice input and sound monitoring.

## 6. Power System

I researched portable power solutions.

My current plan is to use a commercially manufactured 20,000mAh power bank with a 65W-class output.

The power system needs to support the Raspberry Pi, both displays and other components.

I learned that the advertised wattage does not always mean all ports can provide maximum power together. So I need to check the power bank's output specifications.

I will use a ready-made power bank and will not modify its internal battery.

## 7. Storage and Cooling

**Storage:**
- 128GB microSD card.
- Used for Raspberry Pi OS, software and project files.

**Cooling:**
- Heatsinks.
- Cooling fan.
- Ventilation openings in the enclosure.

Cooling is important because the Raspberry Pi and other electronics can become warm during use.

## 8. Enclosure Fabrication Research

I want to design a custom enclosure for NEXUS-10.

My current material choice is PETG because it is commonly used for functional 3D printing.

Approximate initial dimensions:

- Width: 280 mm
- Height: 205 mm
- Closed thickness: 48–55 mm

These are only estimated dimensions. I will change them after measuring the actual components.

The enclosure should have:

- Separate mounting space for both displays.
- Raspberry Pi mounting points.
- Ventilation holes.
- Cooling fan space.
- Cable management channels.
- USB and HDMI port access.
- Hinges and fasteners.
- Removable service panels.
- Sensor openings.
- Space for the power bank.

I will first make a basic CAD model and check the dimensions before printing the final body.

## 9. Software Research

I am planning to use Raspberry Pi OS 64-bit.

For software development, I am considering:

- Python 3
- PySide6 for the interface
- GPIO Zero for GPIO control
- SQLite for storing settings and sensor records
- psutil for system information
- Sensor-specific Python libraries

I want to develop my own interface called NEXUS OS. It will contain a desktop screen and a separate touchscreen control panel.

## 10. Research Time Record

The following is my planned research schedule. Actual time should be filled in after completing each session.

| Research Topic | Planned Time |
|---|---:|
| Raspberry Pi specifications | 45 minutes |
| Display research | 1 hour |
| Sensor research | 1 hour 15 minutes |
| Power system research | 1 hour |
| Enclosure and fabrication | 1 hour 15 minutes |
| Software research | 45 minutes |
| Organising research notes | 30 minutes |
| **Total** | **6 hours 30 minutes** |

## 11. What I Learned

During this research I understood that making a cyberdeck is not only about putting electronic components inside a box.

I have to consider the dimensions, power consumption, heat, ventilation, wiring and compatibility of every component.

I also learned that Raspberry Pi GPIO uses 3.3V logic, so connecting sensors without checking their voltage can damage the board.

The dual-display system looks suitable for my idea, but I still need to test the actual displays and software.

## 12. Future Work

1. Finalise the exact display models.
2. Make a complete component connection plan.
3. Test all sensors individually.
4. Check the power requirements.
5. Design the enclosure in CAD.
6. Create a prototype.
7. Develop the NEXUS OS interface.
8. Test the complete cyberdeck.

## 13. Research References

The following websites were used as research references. I accessed these pages using a mobile phone.

1. Raspberry Pi Official Specifications  
https://www.raspberrypi.com/products/raspberry-pi-4-model-b/specifications/

2. Raspberry Pi Documentation  
https://www.raspberrypi.com/documentation/

3. Raspberry Pi OS  
https://www.raspberrypi.com/documentation/computers/os.html

4. BME280 Documentation  
https://docs.circuitpython.org/projects/bme280/en/latest/

5. BH1750 Sensor Guide  
https://learn.adafruit.com/adafruit-bh1750-ambient-light-sensor

6. MPU6050 Sensor Guide  
https://learn.adafruit.com/mpu6050-6-dof-accelerometer-and-gyro/overview

7. GPIO Zero Documentation  
https://gpiozero.readthedocs.io/

8. OpenSCAD Documentation  
https://openscad.org/documentation

9. PETG 3D Printing Guide  
https://help.prusa3d.com/article/petg_2059

---

**Project:** NEXUS-10  
**Research Status:** Initial hardware and fabrication research  
**Next Stage:** Component verification and enclosure design

###Evidence:

 ![Raspberry Pi Research](Img/Screenshot_2026-12-17-17-54-23-423_com.android.chrome-edit.jpg)
 ![Hardware Research](Img/Screenshot_2026-12-17-17-55-54-262_com.android.chrome-edit.jpg)
 
![Additional Research](Img/Screenshot_2026-12-17-17-56-16-621_com.android.chrome-edit.jpg)

**Total time spent: 6.5hrs
# December 18th: Researching the Hardware

Today I continued researching the hardware for my NEXUS-10 project. I was using my mobile phone for the research because I couldn't access my PC today.

First, I checked the official Raspberry Pi 4 Model B specifications. I focused on its RAM, GPIO pins, USB ports and dual display support. I think the two HDMI outputs will be useful for my idea of having a main display and a smaller touchscreen.

After that I researched the displays. I am planning to use a 10-inch HDMI display for the main screen and a 5-inch touchscreen for controls. The smaller screen will hopefully work as a virtual keyboard, trackpad and sensor dashboard.

I also looked into the sensors I want to include. The BME280 can measure temperature, humidity and pressure, while the BH1750 measures light intensity. I also researched the MPU6050 for movement detection.

Another thing I checked was the power system. I am considering a 20,000mAh power bank with a 65W-class output, but I still need to calculate the total power consumption of all the components.

One thing I realised today is that choosing components is not just about their price. Their dimensions, voltage requirements and compatibility are also important. I need to verify these things before making the final CAD design.


###Evidence:

![Raspberry Pi research](Img/IMG_20261218_162746.jpg)

![Hardware research](Img/IMG_20261218_162813.jpg)

![Component research](Img/IMG_20261218_162828.jpg)

![Browser research](Img/Screenshot_2026-12-18-16-28-47-951_com.android.chrome-edit.jpg)

**Total time spent: 7hrs**




# December 19: Sensor Research and GPIO Planning

## Today's Work

Today I continued working on my NEXUS-10 cyberdeck project. I did most of my work using my mobile phone because I don't own a PC. So I had to manage the research and documentation using mobile apps.

First, I researched the sensors which I am planning to use in NEXUS-10. These include BME280, BH1750, MPU6050, PIR and HC-SR04. I looked into their main functions, communication methods and how they can be useful in my project.

I also researched Raspberry Pi GPIO and I2C communication. One important thing I learned is that Raspberry Pi GPIO uses 3.3V logic and its pins are not 5V tolerant. This is something I need to be careful about while planning the electronics.

After doing the research, I first wrote my research documents in the Notes app on my mobile. I organised the information into separate files so that it is easier to understand later. After checking the documents, I uploaded them to my NEXUS-10 GitHub repository inside the Research folder.

I also started thinking about where the sensors could be placed inside the enclosure. The positions are still not final because I need to check the actual component dimensions before making the CAD design.

## What I Learned

- BME280 can measure temperature, humidity and pressure.
- BH1750 measures surrounding light intensity.
- MPU6050 contains an accelerometer and gyroscope.
- PIR can help detect nearby movement.
- HC-SR04 measures distance using ultrasonic waves.
- Raspberry Pi GPIO uses 3.3V logic.
- I2C uses SDA and SCL communication lines.

## Current Progress

The sensor research and initial GPIO research are documented. The sensor placement is still at the planning stage. No physical sensor testing has been done yet.

## Next Step

My next task is to work on the power distribution plan and understand how the Raspberry Pi, displays, sensors and other components will get their power safely.

## Evidence:


I saved some screenshots during today's research using my mobile phone. These images are from the research I did for the NEXUS-10 sensor and electronics planning.

### Image 1 – Research notes
![Research image 1](Img/IMG_20261219_153640.jpg)

### Image 2 – Sensor research
![Research image 2](Img/IMG_20261219_153659.jpg)

### Image 3 – Hardware research
![Research image 3](Img/IMG_20261219_153735.jpg)

### Image 4 – Electronics research
![Research image 4](Img/IMG_20261219_153721.jpg)

### Image 5 – Additional research
![Research image 5](Img/IMG_20261219_153755.jpg)


**Total time spent: 8hrs**


# December 19 :  BOM and cost management 

## Work Completed

### 1. Raspberry Pi Selection
- Compared Raspberry Pi 3 Model B and Raspberry Pi 4 Model B 8GB.
- Finalized conditional selection based on Hack Club Fabricate funding.
- Tier 2: Raspberry Pi 3B — ₹4,749.
- Tier 1: Raspberry Pi 4B 8GB — ₹18,499.

### 2. Display Configuration
- Reviewed display options and pricing.
- Established the 3.5-inch + 5-inch dual-display configuration.
- Recorded the display purchase links and estimated prices.

### 3. Storage and Power
- Selected a 64GB SanDisk microSD card.
- Included two Zebronics 10,000mAh power banks in the budget.
- Recorded estimated costs and purchase links.

### 4. Sensor Selection
Finalized the planned sensor list:
- BH1750 light sensor.
- BME280 environmental sensor.
- MPU6050 accelerometer and gyroscope.
- SmartElex NS312 PIR motion sensor.
- HC-SR04 ultrasonic sensor.

### 5. Component Exclusions
- Removed heatsink from the BOM.
- Kept USB hub excluded.
- No speaker or microphone.
- Retained the self-designed enclosure approach.

### 6. Budget Documentation
- Organized component prices and purchase links.
- Calculated the common hardware subtotal.
- Added estimated PETG printing, shipping, wiring and miscellaneous expenses.
- Prepared the project budget for both Fabricate funding tiers.
- Documented the estimated project totals.

## Budget Overview

| Configuration | Estimated Total |
|---|---:|
| Tier 2 — Raspberry Pi 3B | ₹16,393–18,393 |
| Tier 1 — Raspberry Pi 4B 8GB | ₹30,143–32,143 |

## Current Project Status

- Hardware selection: Updated
- Component pricing: Documented
- Purchase links: Organized
- Budget estimation: Completed
- CAD enclosure: Pending
- Hardware procurement: Pending
- Assembly and integration: Pending

## Next Steps

1. Continue enclosure CAD development.
2. Finalize component dimensions and internal arrangement.
3. Verify display and sensor compatibility.
4. Confirm Fabricate funding tier.
5. Prepare for hardware procurement.

**Today's Outcome:** Completed the hardware budget planning and organized the NEXUS-10 component procurement documentation.


## Evidence:


![Ultrasonic Sensor](Img/ultrasound%20sensor.jpg)
![Raspberry Pi 4](Img/rpi%204.jpg)
![Power Bank](Img/power%20bank.jpg)
![Raspberry Pi 3B](Img/rpi%203b%20.jpg)
![PIR Sensor](Img/pir%20sensor.jpg)
![BH1750](Img/bh1750.jpg)
![BME280](Img/bme280.jpg)
![MPU6050](Img/mpu6050.jpg)
![3.5-inch Display](Img/3.5%20inch%20.jpg)
![5-inch Display](Img/5%20inch.jpg)
![64GB microSD](Img/64gb%20.jpg)



**Total time spent: 6hrs**


# December 21 :  Wiring Diagram and CAD



Today I continued working on the CAD design of my NEXUS-10 project using FreeCAD.

I worked on the main enclosure body and started creating the outline for the side walls. The main base is designed with rounded corners, and I created another sketch on its top face using two rectangles to make the wall outline.

I also added dimensional constraints to maintain a 2.5 mm gap between the rectangles. The horizontal dimensions were set correctly, but I faced a problem with the vertical constraints (19 and 20). They were showing around 2.64 mm instead of 2.5 mm.

I tried editing the values through the Expression Editor, but decided not to risk disturbing the sketch further. I'll continue fixing these constraints tomorrow.

**Today's progress:**
- Continued the NEXUS-10 enclosure CAD design.
- Created the wall outline sketch.
- Added dimensional constraints.
- Worked on correcting the wall thickness.
- Identified an issue with two vertical constraints.

**Plan for tomorrow:**

I will first fix the remaining sketch constraints and then continue making the enclosure walls. After that, I'll work on the remaining project tasks and prepare everything for the Hack Club Fabricate submission.

The CAD design is still in progress, but today's work helped me move forward with the enclosure structure.


## Evidence:

![Wiring Diagram 1](Img/Wiring%20diagram/Screenshot%202026-12-21%20112456.png)
![Wiring Diagram 2](Img/Wiring%20diagram/Screenshot%202026-12-21%20113011.png)
![Wiring Diagram 3](Img/Wiring%20diagram/Screenshot%202026-12-21%20113512.png)
![Wiring Diagram 4](Img/Wiring%20diagram/Screenshot%202026-12-21%20114217.png)
![Wiring Diagram 5](Img/Wiring%20diagram/Screenshot%202026-12-21%20122123.png)
![Wiring Diagram 6](Img/Wiring%20diagram/Screenshot%202026-12-21%20122237.png)
![Wiring Diagram 7](Img/Wiring%20diagram/Screenshot%202026-12-21%20124452.png)
![Wiring Diagram 8](Img/Wiring%20diagram/Screenshot%202026-12-21%20125717.png)
![Wiring Diagram 9](Img/Wiring%20diagram/Screenshot%202026-12-21%20134101.png)

![CAD Model 1](Img/CAD/Screenshot%202026-12-21%20144504.png)
![CAD Model 2](Img/CAD/Screenshot%202026-12-21%20153614.png)
![CAD Model 3](Img/CAD/Screenshot%202026-12-21%20153854.png)
![CAD Model 4](Img/CAD/Screenshot%202026-12-21%20155223.png)
![CAD Model 5](Img/CAD/Screenshot%202026-12-21%20160929.png)
![CAD Model 6](Img/CAD/Screenshot%202026-12-21%20161105.png)
![CAD Model 7](Img/CAD/Screenshot%202026-12-21%20163214.png)
![CAD Model 8](Img/CAD/Screenshot%202026-12-21%20163347.png)
![CAD Model 9](Img/CAD/Screenshot%202026-12-21%20163749.png)



**Total time spent: 6hrs**

# June 22th: Completed CAD, And Readme.md and also the Firmware


Today was a really productive day for my NEXUS-10 project. I spent around 7 hrs working on the remaining parts and finally completed the main design and documentation work.

First, I completed the CAD design in FreeCAD, including the bottom case, seperate top cover, Raspberry Pi mounting platform, display placeholders and sensor mounting plate. I also arranged the components and saved the CAD files seperately for the case and electronics.

After that, I completed the README with the project details, hardware components, CAD information, firmware and other important sections. I also finished the basic Python firmware, including the sensor monitoring dashboard and setup script.

Overall, most of the design and software work is now completed. The next stage will be getting the components, assembling everything and testing the actual hardware. It feels great to finally reach this stage after all the planning and designing!


## Evidence:

![CAD Screenshot 1](Hardware/CAD/Screenshot%202026-12-22%20192616.png)
![CAD Screenshot 2](Hardware/CAD/Screenshot%202026-12-22%20192627.png)
![CAD Screenshot 3](Hardware/CAD/Screenshot%202026-12-22%20192638.png)
![CAD Screenshot 4](Hardware/CAD/Screenshot%202026-12-22%20192650.png)
![CAD Screenshot 5](Hardware/CAD/Screenshot%202026-12-22%20192705.png)

**Total time spent: 7hrs**

