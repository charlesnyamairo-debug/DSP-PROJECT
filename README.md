# Software-Based Real-Time Heart Rate Monitoring System Using Digital Signal Processing

## 1. Project Description
This project focuses on the design and implementation of a software-based real-time heart rate monitoring system using Digital Signal Processing (DSP).

The system generates simulated Photoplethysmography (PPG) signals and processes them using digital signal processing techniques to estimate heart rate in Beats Per Minute (BPM).

The results are displayed through an interactive dashboard.

## 2. Project Objectives

### Main Objective
To design and implement a software-based real-time heart rate monitoring system using Digital Signal Processing techniques.

### Specific Objectives
- To generate simulated PPG signals.
- To apply digital filtering techniques to reduce noise.
- To detect peaks in the filtered signals.
- To estimate heart rate in BPM.
- To display processed signals and heart rate results through an interactive dashboard.

## 3. Technologies Used
- Python
- NumPy
- SciPy
- Matplotlib
- Streamlit
- Pandas

## 4. Digital Signal Processing Techniques
The system applies:
- Signal generation and sampling.
- Butterworth bandpass filtering.
- Noise reduction.
- Peak detection.
- Heart rate estimation.

## 5. System Features
- Real-time-style signal simulation.
- Interactive Start and Stop controls.
- Adjustable simulated heart rate.
- Adjustable noise level.
- Raw and filtered PPG signal visualization.
- Heart rate estimation in BPM.
- Heart rate history visualization.
- CSV data export.

## 6. How to Run the Project

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

The application will open in a web browser.

## 7. Project Limitation
This software uses simulated PPG signals rather than signals collected directly from a human body. Therefore, it is an educational DSP demonstration and not a clinically validated medical monitoring device.

## 8. Expected Outcome
An interactive software application capable of generating, processing, visualizing simulated PPG signals, and estimating heart rate using Digital Signal Processing techniques.

## 9. Project Status
Development and testing of the software prototype.

---
**Project:** Software-Based Real-Time Heart Rate Monitoring System Using Digital Signal Processing.
