# Driver Drowsiness Detection using Raspberry Pi, MediaPipe & GPIO Alerts

This project detects driver drowsiness in real-time using webcam input. MediaPipe FaceMesh calculates Eye Aspect Ratio (EAR) to identify eye closure duration. If eyes remain closed for too long, the system activates an LED and buzzer to alert the driver.

---

## 🖥️ Language Used
**Python 3**

---

## 🧰 Required Libraries

---

## 🔧 Hardware Setup

| Component | GPIO Pin | Description |
|----------|----------|--------------|
| LED      | 17       | Visual Alert |
| Buzzer   | 27       | Audio Alert |
| Camera   | USB Port | Face Capture |

Each LED must use a 220Ω resistor.

---

## ▶️ Run the Project

Press **'q'** to stop.

---

## ✅ Output Behavior
- Eyes open → LED OFF, Buzzer OFF
- Eyes closed briefly → No alert
- Eyes closed too long → ⚠️ LED + Buzzer Alert

---

## 🎯 Applications
- Driver fatigue monitoring
- Smart vehicle safety systems
- Industrial machine operator monitoring
