# Adaptive Dashboard & Assistive Layout Engine (ADALE)

## Overview
The Adaptive Dashboard & Assistive Layout Engine (ADALE) is a Python-based state tracking and inference engine designed for dynamic Human-Computer Interaction (HCI). Rather than relying on static layouts or manual user configuration, ADALE continuously monitors user telemetry—specifically interaction velocity and error rates—to calculate a real-time Interaction Complexity Score (ICS). 

Based on this heuristic, the system autonomously transitions between **Standard**, **Assistive**, and **Power User** interface modes at runtime, effectively reducing cognitive load for struggling users while removing friction for experts.

## Author
**Ayan Kumar Das**  
University of the Cumberlands  
*Course: Advanced Human-Computer Interaction*

---

## Features
* **Real-Time Telemetry Tracking:** Silently records interaction timestamps and error statuses to build a contextual user profile during the active session.
* **Heuristic Inference Engine (ICS):** Computes a weighted score based on latency and error frequency to determine the user's current cognitive load.
* **Dynamic State Mutation:** Returns JSON payloads that dictate UI rendering logic, including visible panels, font scaling, and assistive guidance banners.
* **Stochastic Simulation Mode:** Includes a testing suite utilizing `random.uniform()` to mimic unpredictable human hesitation and organically validate the adaptation thresholds.

## Prerequisites
* **Python 3.12+**
* **Gradio** (Required for downstream web-based GUI layer integration)
