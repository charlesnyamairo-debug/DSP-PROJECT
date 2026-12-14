
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import time

from scipy.signal import butter, sosfiltfilt, find_peaks


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Heart Rate Monitoring System",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ Real-Time Heart Rate Monitoring System")
st.caption("Software-Based DSP Simulation Using PPG Signals")

st.warning(
    "Educational simulation only. This system generates artificial "
    "PPG signals and does not measure a real person's heart rate."
)


# --------------------------------
# SESSION STATE
# --------------------------------

if "running" not in st.session_state:
    st.session_state.running = False

if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()

if "bpm_history" not in st.session_state:
    st.session_state.bpm_history = []

if "signal_records" not in st.session_state:
    st.session_state.signal_records = []

if "last_bpm" not in st.session_state:
    st.session_state.last_bpm = 0.0


# --------------------------------
# SIDEBAR SETTINGS
# --------------------------------

st.sidebar.header("Monitoring Settings")

simulated_bpm = st.sidebar.slider(
    "Simulated Heart Rate (BPM)",
    min_value=50,
    max_value=150,
    value=75
)

noise_level = st.sidebar.slider(
    "Noise Level",
    min_value=0.0,
    max_value=0.8,
    value=0.2
)

duration = st.sidebar.slider(
    "Signal History (seconds)",
    min_value=5,
    max_value=15,
    value=8
)


# --------------------------------
# START AND STOP CONTROLS
# --------------------------------

col1, col2 = st.columns(2)

with col1:
    if st.button("▶ Start Monitoring", use_container_width=True):
        st.session_state.running = True
        st.session_state.start_time = time.time()

with col2:
    if st.button("■ Stop Monitoring", use_container_width=True):
        st.session_state.running = False


if st.session_state.running:
    st.success("Monitoring Status: RUNNING")
else:
    st.info("Monitoring Status: STOPPED")


# --------------------------------
# DSP AND LIVE MONITORING
# --------------------------------

fs = 100


@st.fragment(
    run_every=1.0 if st.session_state.running else None
)
def live_monitor():

    if not st.session_state.running:
        st.write("Press Start Monitoring to begin.")

        if st.session_state.bpm_history:
            st.subheader("Heart Rate History")

            history_df = pd.DataFrame(
                st.session_state.bpm_history
            )

            st.line_chart(
                history_df,
                x="Time",
                y="BPM"
            )

        return

    # Generate a moving time window
    now = time.time()
    samples = duration * fs

    t = np.arange(samples) / fs
    t_absolute = now - duration + t

    frequency = simulated_bpm / 60.0

    phase = (t_absolute * frequency) % 1

    # Simulated PPG waveform
    ppg_signal = (
        np.exp(-((phase - 0.20) / 0.055) ** 2)
        + 0.35 * np.exp(-((phase - 0.43) / 0.12) ** 2)
    )

    # Baseline variation and noise
    baseline = 0.05 * np.sin(
        2 * np.pi * 0.2 * t_absolute
    )

    noise = np.random.normal(
        0,
        noise_level,
        samples
    )

    raw_signal = ppg_signal + baseline + noise

    # --------------------------------
    # DIGITAL SIGNAL FILTERING
    # --------------------------------

    sos = butter(
        4,
        [0.5, 5],
        btype="bandpass",
        fs=fs,
        output="sos"
    )

    filtered_signal = sosfiltfilt(
        sos,
        raw_signal
    )

    # --------------------------------
    # PEAK DETECTION
    # --------------------------------

    peaks, properties = find_peaks(
        filtered_signal,
        distance=int(fs * 60 / 180),
        prominence=max(0.08, noise_level * 0.35)
    )

    # --------------------------------
    # BPM CALCULATION
    # --------------------------------

    if len(peaks) >= 2:

        intervals = np.diff(peaks) / fs

        estimated_bpm = (
            60 / np.mean(intervals)
        )

    else:
        estimated_bpm = 0.0

    st.session_state.last_bpm = estimated_bpm

    # --------------------------------
    # SAVE BPM HISTORY
    # --------------------------------

    if estimated_bpm > 0:

        st.session_state.bpm_history.append({
            "Time": time.strftime("%H:%M:%S"),
            "BPM": round(estimated_bpm, 2)
        })

        st.session_state.bpm_history = (
            st.session_state.bpm_history[-120:]
        )

    # --------------------------------
    # SAVE SIGNAL HISTORY
    # --------------------------------

    new_records = []

    for i in range(samples - fs, samples):

        new_records.append({
            "Time_seconds": round(t_absolute[i], 3),
            "Raw_PPG": float(raw_signal[i]),
            "Filtered_PPG": float(filtered_signal[i])
        })

    st.session_state.signal_records.extend(
        new_records
    )

    st.session_state.signal_records = (
        st.session_state.signal_records[-6000:]
    )

    # --------------------------------
    # DISPLAY HEART RATE
    # --------------------------------

    st.subheader("Live Monitoring Results")

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Estimated Heart Rate",
        f"{estimated_bpm:.1f} BPM"
    )

    metric2.metric(
        "Simulated Heart Rate",
        f"{simulated_bpm} BPM"
    )

    metric3.metric(
        "Detected Peaks",
        len(peaks)
    )

    # --------------------------------
    # DISPLAY PPG SIGNAL
    # --------------------------------

    st.subheader("PPG Signal Processing")

    fig, ax = plt.subplots(figsize=(12, 4))

    ax.plot(
        t,
        raw_signal,
        label="Raw / Noisy PPG",
        alpha=0.65
    )

    ax.plot(
        t,
        filtered_signal,
        label="Filtered PPG",
        linewidth=1.5
    )

    ax.scatter(
        t[peaks],
        filtered_signal[peaks],
        color="red",
        label="Detected Peaks"
    )

    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Amplitude")
    ax.set_title("Continuous PPG Signal")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)

    plt.close(fig)

    # --------------------------------
    # HEART RATE HISTORY GRAPH
    # --------------------------------

    st.subheader("Heart Rate History")

    if st.session_state.bpm_history:

        history_df = pd.DataFrame(
            st.session_state.bpm_history
        )

        st.line_chart(
            history_df,
            x="Time",
            y="BPM"
        )

    # --------------------------------
    # CSV DOWNLOAD
    # --------------------------------

    st.subheader("Download Monitoring Data")

    if st.session_state.signal_records:

        signal_df = pd.DataFrame(
            st.session_state.signal_records
        )

        st.download_button(
            "Download PPG Signal Data (CSV)",
            data=signal_df.to_csv(index=False),
            file_name="PPG_Signal_History.csv",
            mime="text/csv"
        )

    if st.session_state.bpm_history:

        bpm_df = pd.DataFrame(
            st.session_state.bpm_history
        )

        st.download_button(
            "Download Heart Rate History (CSV)",
            data=bpm_df.to_csv(index=False),
            file_name="Heart_Rate_History.csv",
            mime="text/csv"
        )


# Display the monitoring interface
live_monitor()


# --------------------------------
# DSP INFORMATION
# --------------------------------

st.markdown("---")

st.subheader("Digital Signal Processing Stages")

st.write(
    "1. PPG Signal Generation"
)

st.write(
    "2. Noise Addition"
)

st.write(
    "3. Digital Bandpass Filtering"
)

st.write(
    "4. Peak Detection"
)

st.write(
    "5. Inter-Beat Interval Calculation"
)

st.write(
    "6. Heart Rate Estimation (BPM)"
)

st.markdown("---")

st.caption(
    "Developed for educational DSP project purposes. "
    "This software uses simulated PPG data."
)
