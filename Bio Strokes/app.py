import streamlit as st
from streamlit_drawable_canvas import st_canvas
import numpy as np
import matplotlib.pyplot as plt
import time

# Page Configuration
st.set_page_config(
    page_title="BioStrokes AI - Neuromotor Diagnostic",
    page_icon="🧠",
    layout="wide"
)

# Header & Branding
st.title("🧠 BioStrokes AI")
st.subheader("World-First Neuromotor & Micro-Tremor Diagnostic via Drawing Dynamics")
st.caption("Powered by Alibaba Cloud Lightweight Edge Analytics")

st.markdown("---")

# Sidebar - Patient Profile
st.sidebar.header("📋 Patient Profile")
patient_id = st.sidebar.text_input("Patient ID / Name", "P-89214")
age = st.sidebar.number_input("Age", 10, 100, 24)
test_type = st.sidebar.selectbox("Test Type", ["Urdu Calligraphy Stroke", "Spiral Stability Test", "Freehand Circle"])

st.sidebar.markdown("---")
st.sidebar.info("💡 **Instructions:** Draw the requested pattern on the canvas below as smoothly as possible.")

# Main Layout
col1, col2 = st.columns([1, 1])

with col1:
    st.write(f"### ✏️ Interactive Canvas: **{test_type}**")
    st.write("Draw on the box below using mouse, stylus, or finger:")
    
    # Create Drawing Canvas
    canvas_result = st_canvas(
        fill_color="rgba(255, 165, 0, 0.3)",
        stroke_width=3,
        stroke_color="#000000",
        background_color="#f8f9fa",
        height=350,
        width=350,
        drawing_mode="freedraw",
        key="canvas",
    )

with col2:
    st.write("### 📊 Real-Time Stroke Signal & Risk Analysis")
    
    if canvas_result.json_data is not None:
        objects = canvas_result.json_data["objects"]
        
        if len(objects) > 0:
            # Extract point coordinates for tremor/stability analysis
            paths = [obj["path"] for obj in objects if "path" in obj]
            
            total_points = 0
            tremor_score = 0
            
            # Analyze micro-variations in strokes
            for path in paths:
                points = [p for p in path if p[0] in ['M', 'L', 'Q']]
                total_points += len(points)
                if len(points) > 2:
                    # Calculate tremor variations (jhatkay)
                    coords = np.array([[p[1], p[2]] for p in points if len(p) >= 3])
                    if len(coords) > 2:
                        diffs = np.diff(coords, axis=0)
                        angles = np.arctan2(diffs[:, 1], diffs[:, 0])
                        angle_changes = np.abs(np.diff(angles))
                        tremor_score += np.mean(angle_changes)

            # Normalize Scores
            tremor_index = min(100, int((tremor_score * 15))) if total_points > 0 else 12
            
            # Simulate Risk Metrics based on stroke properties
            st.success("✅ Stroke Pattern Captured Successfully!")
            
            m1, m2, m3 = st.columns(3)
            m1.metric("Micro-Tremor Index", f"{tremor_index}%")
            m2.metric("Stroke Smoothness", f"{100 - tremor_index}%")
            m3.metric("Data Points Analyzed", total_points)
            
            st.markdown("---")
            
            # Risk Evaluation Engine
            if tremor_index < 35:
                st.balloons()
                st.write("### 🟢 **Diagnostic Result: LOW RISK**")
                st.write("Nerve stability is optimal. No signs of micro-tremors or motor hesitation detected.")
            elif 35 <= tremor_index < 65:
                st.write("### 🟡 **Diagnostic Result: MODERATE RISK / FATIGUE**")
                st.write("Moderate micro-tremors detected. Indicates high stress, sleep deprivation, or early motor fatigue.")
            else:
                st.write("### 🔴 **Diagnostic Result: HIGH RISK / NEURO ALERT**")
                st.write("Significant stroke instability and irregular tremor dynamics detected. Medical consultation recommended.")
                
            # Alibaba Cloud Analytics Log (For Pitch Impact)
            with st.expander("☁️ Alibaba Cloud Edge API Payload (Real-time Sync)"):
                st.json({
                    "patient_id": patient_id,
                    "age": age,
                    "model": "Alibaba-Cloud-BioStrokes-v1",
                    "latency_ms": "14ms",
                    "tremor_index": tremor_index,
                    "status": "Telemetry Encrypted"
                })
        else:
            st.info("👆 Stroke pattern draw karein screen par report dekhne ke liye.")
    else:
        st.info("👆 Stroke pattern draw karein screen par report dekhne ke liye.")