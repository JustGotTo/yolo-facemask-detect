import cv2
from ultralytics import YOLO
model_path = r"C:\Users\Vova\PycharmProjects\yolo-maskdetect\mask_yolo\yolov8n_mask5\weights\best.pt"
model = YOLO(model_path)
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to capture frame.")
        break
    results = model(frame, imgsz=512, conf=0.5)

    annotated_frame = results[0].plot()
    cv2.imshow("Mask Detection", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# === 6. Cleanup ===
cap.release()
cv2.destroyAllWindows()