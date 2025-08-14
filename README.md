# ImageDatasetCrawler 🖼️⚡

Automated Python tool to crawl, download, and build structured image datasets for computer vision tasks, including YOLO/Ultralytics object detection and deep learning model training.

---

## Features
- 🌐 Automatically fetch images from Bing search
- 🗂️ Organize images into structured folders by category
- ⚡ Compatible with ML workflows for YOLO, Ultralytics, and other object detection models
- ⏱️ Adjustable number of images per category
- 🚀 Easy to extend for custom datasets

---

## Prerequisites
- Python 3.8+
- pip package manager

---

## Installation

1. **Clone the repository**
```bash
git clone https://github.com/your-username/ImageDatasetCrawler.git
cd ImageDatasetCrawler
```

2. **Create a virtual environment (optional but recommended)**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

---

## Usage

1. Open `download_chocolates.py` (or your main script) and edit the `search_terms` list to include the categories you want to download.

2. Run the script:
```bash
python download_chocolates.py
```

3. Images will be downloaded into the `dataset` folder, organized by category.

---

## Configuration Options

- `LIMIT` – Number of images per category (default: 50)  
- `OUTPUT_DIR` – Folder to save all images (default: `dataset`)  
- `ADULT_FILTER_OFF` – Set to `False` to enable adult content filtering  
- `FORCE_REPLACE` – Set to `True` to replace existing images  
- `TIMEOUT` – Timeout per image request in seconds (default: 60)  

---

## Recommended Use

- Prepare datasets for **YOLO/Ultralytics object detection** models  
- Collect images for **deep learning** computer vision projects  
- Quick dataset building for **image classification** or **object detection**

---

## Dependencies

- [bing-image-downloader](https://pypi.org/project/bing-image-downloader/)

`requirements.txt`:
```
bing-image-downloader==1.4.3
python>=3.8
```
