import os
import urllib.request
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# MediaPipe Face Mesh goz ve agiz nokta indeksleri
LEFT_EYE = [362, 385, 387, 263, 373, 380]
RIGHT_EYE = [33, 160, 158, 133, 153, 144]
MOUTH = [78, 81, 13, 311, 308, 402, 14, 178]

MODEL_URL = "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task"

class FaceDetector:
    def __init__(self, model_path="assets/face_landmarker.task"):
        self.model_path = model_path
        self._ensure_model()

        base_options = python.BaseOptions(model_asset_path=self.model_path)
        options = vision.FaceLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.IMAGE,
            num_faces=1,
            min_face_detection_confidence=0.5,
            min_face_presence_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.detector = vision.FaceLandmarker.create_from_options(options)

    def _ensure_model(self):
        """Model dosyasi yoksa otomatik olarak indirir."""
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        if not os.path.exists(self.model_path):
            print("Yuz tespit modeli indiriliyor, lutfen bekleyin...")
            urllib.request.urlretrieve(MODEL_URL, self.model_path)
            print("Model indirildi.")

    def get_landmarks(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        results = self.detector.detect(mp_image)

        if not results.face_landmarks:
            return None

        h, w, _ = frame.shape
        landmarks = results.face_landmarks[0]
        return [(int(lm.x * w), int(lm.y * h)) for lm in landmarks]