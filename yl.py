from ultralytics import YOLO
import cv2
import sys

# Load the pre-trained YOLOv8 model
model = YOLO("yolov8n.pt")  # You can use yolov8n.pt, yolov8s.pt, yolov8m.pt, etc.

def detect_from_image(image_path):
    results = model(image_path, show=True)
    results[0].save(filename="output.jpg")

def detect_from_video(video_path=0):
    cap = cv2.VideoCapture(video_path)
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        
        results = model(frame)
        annotated_frame = results[0].plot()

        cv2.imshow("YOLOv8 Things Detection", annotated_frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    mode = input("Choose input type (image/video/webcam): ").strip().lower()

    if mode == "image":
        img_path = input("Enter image path: ")
        detect_from_image(img_path)

    elif mode == "video":
        vid_path = input("Enter video path: ")
        detect_from_video(vid_path)

    elif mode == "webcam":
        detect_from_video(0)

    else:
        print("Invalid input type. Choose 'image', 'video', or 'webcam'.")
