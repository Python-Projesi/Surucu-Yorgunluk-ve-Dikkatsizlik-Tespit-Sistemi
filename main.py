import cv2
from src.detector import FaceDetector, LEFT_EYE, RIGHT_EYE, MOUTH
from src.metrics import calculate_ear, calculate_mar
from src.alarm import AlarmSystem

# Kalibrasyon esik degerleri
EAR_THRESHOLD = 0.23
EAR_CONSEC_FRAMES = 25
MAR_THRESHOLD = 0.60

def draw_points(frame, landmarks, indices, color=(0, 255, 0)):
    for idx in indices:
        cv2.circle(frame, landmarks[idx], 2, color, -1)

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Hata: Web kamerasi acilamadi.")
        return

    detector = FaceDetector()
    alarm = AlarmSystem()
    closed_frames = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        landmarks = detector.get_landmarks(frame)

        if landmarks:
            draw_points(frame, landmarks, LEFT_EYE, (0, 255, 0))
            draw_points(frame, landmarks, RIGHT_EYE, (0, 255, 0))
            draw_points(frame, landmarks, MOUTH, (255, 255, 0))

            left_ear = calculate_ear(landmarks, LEFT_EYE)
            right_ear = calculate_ear(landmarks, RIGHT_EYE)
            avg_ear = (left_ear + right_ear) / 2.0
            mar = calculate_mar(landmarks, MOUTH)

            cv2.putText(frame, f"EAR: {avg_ear:.2f}", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            cv2.putText(frame, f"MAR: {mar:.2f}", (20, 75),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

            # Yorgunluk kontrolu
            if avg_ear < EAR_THRESHOLD:
                closed_frames += 1
                if closed_frames >= EAR_CONSEC_FRAMES:
                    alarm.start()
                    cv2.rectangle(frame, (0, 0), (frame.shape[1], frame.shape[0]), (0, 0, 255), 10)
                    cv2.putText(frame, "UYARI: YORGUNLUK TESPIT EDILDI!", (40, 140),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 3)
            else:
                closed_frames = 0
                alarm.stop()

            # Esneme kontrolu
            if mar > MAR_THRESHOLD:
                cv2.putText(frame, "Esneme Tespit Edildi - Mola Verin", (40, 185),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 2)
        else:
            alarm.stop()

        cv2.imshow("Surucu Yorgunluk Tespit Sistemi", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    alarm.stop()
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()