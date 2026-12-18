import numpy as np

def euclidean_distance(p1, p2):
    return float(np.linalg.norm(np.array(p1) - np.array(p2)))

def calculate_ear(landmarks, eye_indices):
    """Goz Aciklik Orani (Eye Aspect Ratio) hesaplar."""
    p1, p2, p3, p4, p5, p6 = [landmarks[i] for i in eye_indices]
    vertical_1 = euclidean_distance(p2, p6)
    vertical_2 = euclidean_distance(p3, p5)
    horizontal = euclidean_distance(p1, p4)
    if horizontal == 0:
        return 0.0
    return (vertical_1 + vertical_2) / (2.0 * horizontal)

def calculate_mar(landmarks, mouth_indices):
    """Agiz Aciklik Orani (Mouth Aspect Ratio) hesaplar."""
    p1, p2, p3, p4, p5, p6, p7, p8 = [landmarks[i] for i in mouth_indices]
    vertical = (
        euclidean_distance(p2, p8)
        + euclidean_distance(p3, p7)
        + euclidean_distance(p4, p6)
    ) / 3.0
    horizontal = euclidean_distance(p1, p5)
    if horizontal == 0:
        return 0.0
    return vertical / horizontal