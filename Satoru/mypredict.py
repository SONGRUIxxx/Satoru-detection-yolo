from ultralytics import YOLO

model = YOLO(r"D:\Temporary\ultralytics-8.3.163\runs\detect\train5\weights\best.pt")
model.predict(
    source=r"D:\Temporary\IMG_0415.MOV",
    save=False,
    show=True,
)