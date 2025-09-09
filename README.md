###**🚗 Smart Car Parking IoT**
📖 Project Overview

This project is a Smart Car Parking System with Mobile Application.
It demonstrates how IoT sensors and a mobile app can be used to manage parking slots efficiently.

Sensors detect when a car is present in a parking slot.

Data is sent to the system for real-time updates.

A Flutter-based mobile app displays slot availability to users.


--
##⚙️ Setup Steps

Clone this repository and open it in your editor.

Install dependencies using flutter pub get.

Run the application on your preferred platform (Android, iOS, or web) using flutter run.

Simulated sensor data is already integrated for demonstration.

Run the Tkinter simulation:
python3 smart_parking_tk.py

--
##🚧 Challenges Faced

Compatibility issues between different Flutter versions.

Ensuring real-time updates between the IoT system and the app.

Designing a simple but effective user interface.

Simulating hardware sensors in a software-only environment.

--
##🛠️ How the Simulation Works

Parking slots are represented in the app’s interface.

Each slot’s status (occupied / empty) is updated based on simulated IoT sensor data.

The app continuously refreshes to show the real-time availability of slots.
---

##🔧 Sensors / Devices Emulated

Since this project is a simulation, the following devices are emulated:

IR (Infrared) Sensors – used to detect the presence of cars in slots.

ESP8266/NodeMCU (simulated) – sends data from sensors to the cloud/app.

Mobile App (Flutter) – displays slot availability.

--
##🚀 Future Improvements

Integrate with Firebase for real IoT data storage.

Add payment integration (e.g., pay-per-parking-slot).

Use Google Maps API to show parking locations.

Implement notifications to alert users when slots are available.

Deploy on Raspberry Pi or ESP8266 for real-world testing.

---
##👤 Author

LUTWAMA JOEL MARTHAN






