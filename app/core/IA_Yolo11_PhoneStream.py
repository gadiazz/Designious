import cv2
from ultralytics import YOLO
import time
# Abrir cámara del telefonoStream
cap = cv2.VideoCapture("http://192.168.0.109:10555/video")

# Load the YOLO model
model = YOLO("yolo26n.pt")
last_time = 0


if not cap.isOpened():
    print(" No se pudo abrir la cámara")
    exit()

print("📡 Streaming en vivo... presiona 'q' para salir")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print(" Error leyendo la cámara")
        break
    
    current_time = time.time()

    # Solo ejecutar YOLO cada 1 segundo
    #if current_time - last_time >= 0.5:
    IA_result = model(frame)

    # Obtener el primer resultado y anotarlo
    annoted_frame = IA_result[0].plot()  
    # Mostrar imagen en tiempo real
    #cv2.imshow("Streaming", frame)
    cv2.imshow("IA_Yolo_Inference", annoted_frame)
    last_time = current_time   

    # Salir con 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
