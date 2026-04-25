<h1 align="center">🚨 Early Warning Weapons Detection & Alert System</h1>

An AI-powered surveillance system that detects weapons in real-time using CCTV feeds and instantly alerts authorities. Designed to enhance public safety by enabling faster response and reducing reliance on manual monitoring.

---

## 🔍 Overview
This system uses deep learning to identify firearms and other dangerous objects in live video streams. Upon detection, it triggers automated alerts to security personnel, ensuring proactive threat prevention in high-risk environments.

---

## 🚀 Applications
- Public events (festivals, concerts, markets)
- Smart city surveillance
- Crowded areas (stations, malls)
- 24/7 automated security monitoring
- Early threat detection & prevention

---

## 🎯 Objectives
- Detect threats before incidents occur  
- Reduce human monitoring effort  
- Improve response time with real-time alerts  
- Ensure safety in public and restricted areas  
- Minimize false alarms using context awareness  

---

## 🛠 Tech Stack
- Python  
- YOLOv8  
- Streamlit  

---

## 📊 Model Performance
- **Precision:** 89.73%  
- **Recall:** 50.75%  
- **mAP@50:** 59.26%  
- **mAP@50-95:** 37.79%  

📌 Dataset: https://app.roboflow.com/ganesh-lbmbj/weapons-detection-xtbsk/2  
📌 Notebook: https://www.kaggle.com/code/ganeshmohane/yolov8-v3-0-weapon-detection-model  

---

## 🖥 Features
- Real-time weapon detection  
- Live CCTV monitoring  
- Automated alert system (Email)  
- Detection visualization  
- Context-aware filtering (reduces false positives)  

---

## 🧠 Context Awareness (Advanced)
To reduce false alarms, the system can:
- Use a GenAI layer (experimental branch: `feature/genai_layer`)  
- Or apply a multi-model pipeline:
  - Weapon detection model  
  - Scene/background detection model  

Example: Knife in kitchen → Safe  
Knife in public space → Threat  

---

## ⚙️ Installation
```bash
git clone https://github.com/ganeshmohane/early-warning-weapons-detection-alert-system
cd codebase
python -m venv venv
venv/scripts/activate   # Windows
pip install uv
uv pip install -r requirements.txt
