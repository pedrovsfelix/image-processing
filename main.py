import cv2
from ultralytics import YOLO
import serial
import time

porta_serial = 'COM5'
baud_rate = 9600

ID_GARRAFA = 39

try:
    arduino = serial.Serial(porta_serial, baud_rate, timeout=1)
    time.sleep(2)
    print("Arduino conectado")
except:
    print("Arduino não encontrado")
    arduino = None

model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0)

garrafa_na_cena_anterior = False

while True:

    start = time.time()

    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame,(640,480))

    results = model(frame, conf=0.5)

    garrafa_detectada_agora = False

    for r in results:
        for box in r.boxes:

            cls = int(box.cls)

            if cls == ID_GARRAFA:

                garrafa_detectada_agora = True

                x1,y1,x2,y2 = map(int,box.xyxy[0])
                conf = float(box.conf[0])

                cv2.rectangle(frame,(x1,y1),(x2,y2),(255,0,0),2)

                texto = f"Garrafa {conf:.2f}"
                cv2.putText(frame,texto,(x1,y1-10),
                            cv2.FONT_HERSHEY_SIMPLEX,0.6,(255,0,0),2)

    if arduino:

        if garrafa_detectada_agora and not garrafa_na_cena_anterior:

            arduino.write(b'H')
            print("Garrafa detectada")
            garrafa_na_cena_anterior = True

        elif not garrafa_detectada_agora and garrafa_na_cena_anterior:

            arduino.write(b'L')
            print("Garrafa sumiu")
            garrafa_na_cena_anterior = False

    end = time.time()
    fps = 1/(end-start)

    cv2.putText(frame,f"FPS:{fps:.1f}",(10,30),
                cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)

    cv2.imshow("Deteccao Industria 4.0",frame)

    if cv2.waitKey(1)==27:
        break

cap.release()

if arduino:
    arduino.close()

cv2.destroyAllWindows()
