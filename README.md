# 🌿 Tello Plant Health Detection

Real-time plant health detection using a **DJI Tello drone** and a **custom YOLOv8 model**. The drone streams live video, runs inference, and displays detected plant conditions on-screen.

---

## 🚀 Features
- Live video stream from DJI Tello  
- Real-time object detection using YOLOv8  
- Custom-trained model (`best.pt`)  
- Annotated bounding boxes with confidence scores  
- Lightweight setup (runs on a laptop)

---

## 🧠 How It Works
1. Connects to the Tello drone  
2. Starts video streaming  
3. Captures frames continuously  
4. Runs YOLOv8 inference on each frame  
5. Displays detections in real time  

---

## 📦 Requirements

Install dependencies:

```bash
pip install opencv-python djitellopy ultralytics
