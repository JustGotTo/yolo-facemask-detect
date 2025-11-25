from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO("yolov8n.pt")

    # 2. Train
    results = model.train(
        data=r"C:/Users/Vova/Downloads/archive/dataset/mask_data.yaml",
        epochs=50,
        imgsz=512,
        batch=-1,     # auto
        cache=True,
        workers=0,
        project="mask_yolo",
        name="yolov8n_mask",
        patience=10,  # early stopping
    )