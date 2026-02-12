from ultralytics import YOLO

model = YOLO("yolo11n.pt")

model.train(
    data="data.yaml",
    epochs=10,
    imgsz=640,
    batch=8,
    device="cpu"
)
# from ultralytics import YOLO

# model = YOLO("yolo11n.pt")

# model.train(
#     data="data.yaml",
#     epochs=10,
#     imgsz=640,
#     batch=8,
#     device="cpu"
# )

# from ultralytics import YOLO
# import os

# # ------------------ Paths ------------------
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# DATA_YAML = os.path.join(
#     BASE_DIR,
#     "data.yaml"
# )

# # ------------------ Load YOLOv11 Model ------------------
# model = YOLO("yolov11n.pt")

# # ------------------ Train ------------------
# model.train(
#     data=DATA_YAML,      # absolute path
#     epochs=50,           # 10 is too low
#     imgsz=640,
#     batch=8,             # reduce to 4 if RAM issues
#     device="cpu",
#     workers=2,           # important for Windows stability
#     project="runs/detect",
#     name="blood_cells_v11"
# )