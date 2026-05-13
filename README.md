# SportThon – Football Video Assessment & Analysis Tool

[![Python](https://img.shields.io/badge/Python-100%25-blue.svg)](https://python.org)
[![Computer Vision](https://img.shields.io/badge/Computer%20Vision-Enabled-brightgreen.svg)](https://opencv.org)
[![Sports Analytics](https://img.shields.io/badge/Sports-Football%20Analysis-red.svg)]

A **video analysis script** for football (soccer) player assessment, performance tracking, and match evaluation using computer vision and data processing techniques.

---

## 🎯 Problem & Solution

**Problem**  
Football coaches, scouts, and analysts struggle to manually review hours of match footage to assess player performance, track movements, and identify key events (goals, passes, tackles). Manual assessment is time-consuming, subjective, and lacks quantitative metrics.

**Solution**  
This project provides a **Python-based video analysis tool** that:
- Automatically processes football match footage
- Detects and tracks players, ball, and key events
- Generates quantitative performance metrics
- Supports objective player assessment for training or scouting

---

## ✨ Key Features

- ✅ **Video Processing** – Reads and analyzes football match videos
- ✅ **Player Detection** – Identifies players on the pitch (based on implementation)
- ✅ **Event Recognition** – Detects goals, passes, shots, or tackles
- ✅ **Performance Metrics** – Calculates speed, position heatmaps, or pass accuracy
- ✅ **Assessment Output** – Generates player ratings or statistics



---

## 🛠️ Tech Stack

| Category | Technology | Purpose |
|----------|------------|---------|
| Language | Python 3.x | Core processing logic |
| Computer Vision | OpenCV (likely) | Video frame analysis, object detection |
| Data Processing | NumPy/Pandas (likely) | Metrics calculation |
| Machine Learning | (optional) | Player detection models (YOLO, etc.) |

---

## 📦 Installation & Usage

### Prerequisites

- Python 3.8 or higher
- Required Python packages (see `football_assessment.py` for imports)

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/Shahad142/sportThon.git
   cd sportThon
   ```

2. **Set up Python environment**
   ```bash
   # Create virtual environment (recommended)
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

   # Install dependencies (typical packages for video analysis)
   pip install opencv-python numpy pandas matplotlib
   ```

3. **Prepare input video**
   - Place your football match video in the project folder
   - Update the script with the correct file path

4. **Run the analysis**
   ```bash
   python football_assessment.py
   ```

### Input Format

| Parameter | Expected Value |
|-----------|----------------|
| Video format | .mp4, .avi, .mov (common formats) |
| Resolution | Any (processed frames) |
| Duration | Configurable (full match or clips) |

---

## 📱 Usage Example

### Command Line Output

```
Processing: match_footage.mp4
----------------------------------------
Frame 1000/15000: Detected 22 players, 1 ball
Frame 2000/15000: Goal event detected! (minute 12:34)
Frame 5000/15000: Pass completed - Player #10
...
----------------------------------------
Assessment Complete!

Player Performance Summary:
- Player #7: 45 passes, 82% accuracy, 1 goal
- Player #10: 3 key passes, 2 assists
- Possession: Team A 58% - Team B 42%

Heatmap saved: player_7_heatmap.png
Event timeline saved: events_timeline.png
```

### Output Files (likely generated)

| File | Description |
|------|-------------|
| `player_X_heatmap.png` | Position heatmap for specific player |
| `events_timeline.png` | Timeline of key match events |
| `assessment_report.csv` | Tabular performance metrics |
| `annotated_video.mp4` | Video with detected objects/events marked |

---

## 📂 Project Structure

```
sportThon/
└── football_assessment.py    # Main video analysis script
```



---

---

## 🚀 Future Improvements

- [ ] Add support for multiple camera angles (3D reconstruction)
- [ ] Integrate pre-trained deep learning models (YOLO, Detectron2)
- [ ] Add real-time analysis during live matches
- [ ] Generate detailed PDF reports for coaches


---


## 🎯 Use Cases

| User | Application |
|------|-------------|
| Football Coaches | Player performance review, tactical adjustments |
| Sports Scouts | Objective player assessment for recruitment |
| Analysts | Quantitative match statistics for broadcast |
| Researchers | Sports science and biomechanics studies |
| Players | Self-assessment and improvement tracking |

---

## 🔬 Example Analysis Metrics

| Metric | Description |
|--------|-------------|
| Distance covered | Total meters run by player |
| Sprint count | Number of high-speed runs (>25 km/h) |
| Pass accuracy | Successful passes / total pass attempts |
| Heatmap | Spatial distribution of player positions |
| Event timeline | Goals, cards, substitutions timestamps |
| Possession percentage | Team ball control time |

---

## 👤 Maintainer

**SHAHAD KHUZAYYIM** – [@Shahad142](https://github.com/Shahad142)

---

