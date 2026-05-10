# 🏎️ F1 Real-Time Telemetry & Analytics System

## 📝 Project Overview
This is a high-performance distributed system for collecting, processing and visualizing telemetry from a racing car in real time. The project simulates the route of the **Chinese Grand Prix (Shanghai)**.

The system demonstrates the integration of components in different programming languages ​​(**C# .NET 10** and **Python**) via the **RabbitMQ** message broker, which is a typical scenario for complex industrial and DefTech solutions.

## 🏗️ System Architecture
The project is built on a modular principle (Event-Driven Architecture):

1. **Telemetry Producer (.NET 10):** A high-speed service in C# that simulates the operation of car sensors. It takes into account the track profile (sectors, turns) and sends data to a queue at a frequency of 10 Hz.
2. **Message Broker (RabbitMQ):** Provides reliable message delivery between the generator and the analytics module.
3. **Analytics Consumer (Python):** A data processing service that calculates **EMA (Exponential Moving Average)** to filter out sensor noise and detect tire wear trends.
4. **Live Dashboard (Matplotlib):** A visualization tool that displays the current state of the car and analytics results in real time.

## 🛠️ Technology stack
* **Backend:** .NET 10 (C#), Python 3.9+
* **Messaging:** RabbitMQ (CloudAMQP)
* **Data Analysis:** Pandas, NumPy
* **Visualization:** Matplotlib (FuncAnimation)
* **Infrastructure:** Docker, Docker Compose, TimescaleDB (optional)

## 📊 Mathematical model
The Exponential Moving Average (EMA) algorithm is used to process tire temperatures in real time. This allows the system to ignore short-term sensor "noise":

$$EMA_t = \alpha \cdot X_t + (1 - \alpha) \cdot EMA_{t-1}$$

Where $\alpha = 0.2$ is a smoothing factor that provides a balance between response speed and data stability.
