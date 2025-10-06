# railguard_quick.py
import cv2, time, threading   # pyright: ignore[reportMissingImports]
from ultralytics import YOLO  # pyright: ignore[reportMissingImports]
import platform, subprocess

# load model (will download on first run)
model = YOLO("yolov8n.pt")
CONF = 0.6
CAM = 0

def beep():
    if platform.system()=="Windows":
        import winsound; winsound.Beep(1000,400)
    elif platform.system()=="Darwin":
        subprocess.call(["afplay","/System/Library/Sounds/Glass.aiff"])
    else:
        print("\a", end="", flush=True)

cap = cv2.VideoCapture(CAM)
while True:
    ret, frame = cap.read()
    if not ret: break
    res = model(frame, verbose=False)
    annotated = res[0].plot()
    alert=False
    for box in res[0].boxes:
        conf = float(box.conf[0])
        if conf>CONF:
            alert=True
    if alert:
        cv2.putText(annotated, "ALERT: OBJECT DETECTED", (10,40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255),2)
        threading.Thread(target=beep,daemon=True).start()
    cv2.imshow("RailGuard Demo", annotated)
    if cv2.waitKey(1)&0xFF==ord('q'): break
cap.release(); cv2.destroyAllWindows()
