Here you go 👇 — the **complete README.md** in **Markdown** (ready to paste directly):

````markdown
# 🛍️ Retail People Counter

A **real-time people counting system** for retail stores, gyms, events, and more — powered by **YOLOv8 + OpenCV**.  
Now supports both **video/live streams** and **single image detection**.

![People Counter](https://img.shields.io/badge/YOLOv8-Optimized-green) ![Python](https://img.shields.io/badge/Python-3.8+-blue) ![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-orange)

<img width="2560" height="1440" alt="Image Screenshot" src="https://github.com/Nasir-Sharif/Yolov8-People-Counting-Realtime-Video-Image-/blob/2c6035f95d17470b9e1e39151b8f0d73511cdaa5/result.jpg" />

---

## 🎯 Features

* **🎬 Real-time People Detection**: YOLOv8 models (nano → x) supported  
* **📊 Entry/Exit Flow Counting**: Detects direction (entry vs exit) across a configurable line  
* **🖼️ Single Image Support**: Detect people in static images  
* **🎥 Multiple Inputs**: Works with videos, webcam, and images  
* **⚡ Optimized Performance**: Frame resizing, skipping, and ROI masking  
* **🚨 Alert System**: Customizable max capacity warning overlay  
* **💾 Save Results**: Export processed videos or annotated images  
* **🎛️ Command Line Control**: Flexible CLI for easy usage  

---

## 🛠️ Installation

### Prerequisites
* Python 3.8 or higher  
* pip package manager  

### Quick Setup

1. **Clone the repository**
```bash
git clone https://github.com/Nasir-Sharif/Yolov8-People-Counting-Realtime-Video-Image-.git
cd Yolov8-People-Counting-Realtime-Video-Image-
````

2. **Create virtual environment**

```bash
python -m venv venv
# On Linux/Mac
source venv/bin/activate
# On Windows
venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

### 🎥 Video Mode

**Basic video processing**

```bash
python main.py --video input.mp4
```

**Save output video with overlays**

```bash
python main.py --video input.mp4 --output results.mp4
```

**Webcam mode**

```bash
python main.py --webcam
```

---

### 🖼️ Image Mode

**Detect people in a single image**

```bash
python main.py --image input.jpg
```

**Save output image with bounding boxes**

```bash
python main.py --image input.jpg --output output.jpg
```

---

### 🔧 Advanced Examples

**High accuracy mode (large model)**

```bash
python main.py --video mall.mp4 --model yolov8l.pt --confidence 0.3 --line horizontal
```

**Fast real-time mode (nano model)**

```bash
python main.py --webcam --model yolov8n.pt --confidence 0.25
```

**Custom confidence + vertical line**

```bash
python main.py --video corridor.mp4 --confidence 0.4 --line vertical
```

---

## 📋 Command Reference

```bash
python main.py [OPTIONS]
```
```
python Main(1).py 

### Inputs (choose one)

| Argument           | Description          |
| ------------------ | -------------------- |
| `--video path.mp4` | Process video file   |
| `--image path.jpg` | Process single image |
| `--webcam`         | Use webcam feed      |

### Options

| Argument       | Default    | Description                             |
| -------------- | ---------- | --------------------------------------- |
| `--output`     | None       | Save processed output (video/image)     |
| `--model`      | yolov8n.pt | YOLOv8 model (n, s, m, l, x)            |
| `--confidence` | 0.3        | Detection confidence (0–1)              |
| `--line`       | horizontal | Line orientation: horizontal / vertical |

---

## 📈 How It Works

1. **YOLOv8 Detection** – detects people (class=0) with configurable confidence
2. **Tracking** – simple nearest-neighbor to keep IDs consistent
3. **Line Crossing** – counts entries/exits depending on movement direction
4. **Visualization** – bounding boxes, IDs, counts, alerts drawn in real-time

---

## 📊 Example Outputs

**Console (horizontal line, video):**

```
🎯 Line orientation: horizontal
📍 Horizontal entry line at y=360
✅ ROI mask set
🚨 ALERT: Too many people inside!
✅ Capacity back to normal
```

**Visual Display Elements:**

* Green line → Entry/exit boundary
* Blue boxes → Detected people with IDs
* Stats panel → Net count, entries, exits
* Red alert text if capacity exceeded

---

## 📁 Project Structure

```
Yolov8-People-Counting-Realtime-Video-Image-/
├── main.py              # Main script (video + image support)
├── requirements.txt     # Dependencies
├── README.md            # This guide
├── clips/               # Store your test videos/images
└── venv/                # Virtual environment (ignored)
```

---

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch
3. Commit changes
4. Open a Pull Request

---

## 📄 License

Licensed under the **MIT License**.

---

## 🙏 Acknowledgments

* **Ultralytics** – YOLOv8
* **OpenCV** – Computer vision library
* **COCO Dataset** – Person detection training data

---

✨ Built for real-time **retail analytics, flow monitoring, and crowd management**.


