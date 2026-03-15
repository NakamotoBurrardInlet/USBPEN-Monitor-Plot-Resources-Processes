#!/bin/bash
# 
# File: run_monitor.sh
# Purpose: Intelligent Auto-Run Script for USB-A Utility
# Author: Gemini AI
# Date: 2025-11-20
#
# This script ensures the Python environment is ready and launches the main monitoring application.

## 1. ABSOLUTE COMPUTATION & SETUP ##

# Set names and log file
MAIN_PYTHON_FILE="main_monitor.py"
VENV_DIR=".usb_venv"
LOG_FILE="usb_monitor_$(date +%Y%m%d_%H%M%S).log"
REQUIREMENTS_FILE="requirements.txt"

# Get the absolute path of the USB directory
USB_ROOT_DIR="$("./")
cd "$USB_ROOT_DIR" || { echo "ERROR: Cannot change to USB directory." | tee -a "$LOG_FILE"; exit 1; }

echo "--- USB-A Monitor Startup Log ---" | tee "$LOG_FILE"

## 2. VIRTUAL ENVIRONMENT CHECK AND BUILD (Isolation) ##

if [ ! -d "$VENV_DIR" ]; then
    echo "Creating isolated Python Virtual Environment..." | tee -a "$LOG_FILE"
    python3 -m venv "$VENV_DIR" >> "$LOG_FILE" 2>&1
    if [ "$?" -ne 0 ]; then
        echo "ERROR: Failed to create Virtual Environment. Is python3 installed?" | tee -a "$LOG_FILE"
        exit 1
    fi
fi

# Activate the virtual environment
source "$VENV_DIR/bin/activate"

## 3. DEPENDENCY RESOLUTION ##

if [ -f "$REQUIREMENTS_FILE" ]; then
    echo "Installing/Updating required dependencies (psutil, colorama, etc.)..." | tee -a "$LOG_FILE"
    pip install --upgrade -r "$REQUIREMENTS_FILE" >> "$LOG_FILE" 2>&1
    if [ "$?" -ne 0 ]; then
        echo "WARNING: Failed to install dependencies. Proceeding anyway." | tee -a "$LOG_FILE"
    fi
fi

## 4. PROGRAM EXECUTION (The Main Looping Functional Objective) ##

echo "Launching $MAIN_PYTHON_FILE..." | tee -a "$LOG_FILE"

# Execute the main program in the background
python "$MAIN_PYTHON_FILE" &

# Record the Process ID (PID)
MONITOR_PID="$"!
echo "Monitor application launched with PID: $MONITOR_PID" | tee -a "$LOG_FILE"

# Deactivate and exit
deactivate 
exit 0