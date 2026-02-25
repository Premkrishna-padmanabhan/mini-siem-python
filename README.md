# Mini SIEM - Python Log Monitoring Tool

## Overview
This is a lightweight SIEM (Security Information and Event Management) system built in Python.

It detects:
- Brute force login attacks (5 failed attempts within 2 minutes)
- Administrative login activity

## Features
- Log parsing
- Time-based attack detection
- MITRE ATT&CK mapping
- JSON alert generation
- Modular project structure

## Project Structure
logs/ → Contains sample log files  
src/ → Core SIEM logic  
alerts.json → Generated alerts  

## How to Run
1. Navigate to src folder
2. Run:
   python main.py

## Sample Output
[HIGH] Brute Force detected
[MEDIUM] Admin Login detected