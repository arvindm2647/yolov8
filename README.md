# 🧠 YOLOv8 Object Detection with Ultralytics

This project demonstrates real-time object detection using the **YOLOv8** model from [Ultralytics](https://github.com/ultralytics/ultralytics). It allows detection on images, videos, or live webcam feed using OpenCV.

---

## 📸 Features

- Object detection on **images**, **videos**, and **webcam**
- Real-time annotated object display using OpenCV
- Saves output image with detections (`output.jpg`)
- Simple to run and customize

---

## 🛠️ Requirements

Install the dependencies using `pip`:

```bash
pip install ultralytics opencv-python
```

> ✅ Note: The YOLOv8 model (`yolov8n.pt`) will be downloaded automatically the first time it's used.

---

## 🚀 How to Run the Script

```bash
python yolo_detect.py
```

You will be prompted to choose the input type:

### 1. Detect from an Image
```text
Choose input type (image/video/webcam): image
Enter image path: path/to/your/image.jpg
```

- Output is saved as `output.jpg`.

### 2. Detect from a Video File
```text
Choose input type (image/video/webcam): video
Enter video path: path/to/your/video.mp4
```

- Detections are shown frame-by-frame.

### 3. Detect from Webcam
```text
Choose input type (image/video/webcam): webcam
```

- Webcam stream will open in a window.
- Press `q` to quit.

---

## 📂 File Structure

```
├── yolo_detect.py       # Main detection script
├── output.jpg           # Output image after detection (if image mode is used)
├── README.md            # This file
```

---

## 🧠 YOLOv8 Models

The default model used is `yolov8n.pt` (nano version for speed). You can change it in the script:

```python
model = YOLO("yolov8n.pt")  # change to yolov8s.pt, yolov8m.pt, etc.
```

---

## 📸 Sample Output

After running detection on an image, the result will be saved as `output.jpg` with boxes around detected objects.

---

## 🧾 License

This project is for educational and research purposes only. Refer to [Ultralytics license](https://github.com/ultralytics/ultralytics/blob/main/LICENSE) for model usage.

---

## 📚 References

- [Ultralytics YOLOv8 Documentation](https://docs.ultralytics.com/)
- [YOLOv8 GitHub Repository](https://github.com/ultralytics/ultralytics)

