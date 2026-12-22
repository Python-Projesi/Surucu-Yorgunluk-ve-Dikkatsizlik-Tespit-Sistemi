#  Sürücü Yorgunluk ve Dikkatsizlik Tespit Sistemi (Driver Drowsiness Detection System)

Bu proje, bilgisayarlı görüş ve yapay zeka teknikleri kullanarak sürücünün yorgunluk ve dikkatsizlik durumunu anlık olarak tespit eden bir Python uygulamasıdır. Web kamerası üzerinden sürücünün yüzünü takip ederek göz kırpma oranını (EAR - Eye Aspect Ratio) hesaplar ve tehlike durumunda sesli/görsel uyarı verir.

---

##  Özellikler
*   **Gerçek Zamanlı Takip:** OpenCV ve MediaPipe / dlib kullanarak anlık yüz ve göz analizi.
*   **EAR (Göz Oranı) Algoritması:** Gözlerin kapalı kalma süresini ve kırpma sıklığını hassas bir şekilde hesaplar.
*   **Uyarı Sistemi:** Sürücü belirli bir süre gözlerini kapalı tuttuğunda veya esnediğinde otomatik alarm tetikleme.
*   **Kolay Kurulum:** Hafif kütüphaneler sayesinde orta seviye donanımlarda bile akıcı çalışma.
## Kullanılan Teknolojiler
- **Python 3.x**
- **OpenCV (`opencv-python`)** – Kamera akışı ve görüntü işleme
- **MediaPipe (`mediapipe`)** – FaceLandmarker ile gerçek zamanlı yüz ve göz noktası tespiti
- **NumPy (`numpy`)** – EAR ve MAR mesafe hesaplamaları
- **Pygame (`pygame-ce`)** – Kesintisiz sesli alarm sistemi

## Proje Yapısı
```text
Surucu-Yorgunluk-ve-Dikkatsizlik-Tespit-Sistemi/
├── src/
│   ├── __init__.py
│   ├── detector.py
│   ├── metrics.py
│   └── alarm.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md