import cv2
from ultralytics import YOLO

# Carregar modelo pré-treinado (nano é mais rápido)
model = YOLO('yolov8n.pt') 

# Abrir a webcam (0 geralmente é a padrão)
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if success:
        # Rodar inferência do YOLO no frame
        results = model(frame)

        # Visualizar os resultados
        annotated_frame = results[0].plot()
        cv2.imshow("YOLO na Webcam", annotated_frame)

        # Sair com a tecla 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break

cap.release()
cv2.destroyAllWindows()