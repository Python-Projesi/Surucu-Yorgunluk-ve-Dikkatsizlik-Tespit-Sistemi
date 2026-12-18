import cv2

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Hata: Web kamerasi acilamadi.")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Surucu Yorgunluk Tespit Sistemi", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()