import os
import wave
import struct
import math
import pygame

class AlarmSystem:
    def __init__(self, sound_path="assets/alarm.wav"):
        self.sound_path = sound_path
        self.is_playing = False
        self._ensure_sound_file()
        pygame.mixer.init()
        self.sound = pygame.mixer.Sound(self.sound_path)

    def _ensure_sound_file(self):
        """Ses dosyasi yoksa otomatik olarak uyari bip sesi olusturur."""
        os.makedirs(os.path.dirname(self.sound_path), exist_ok=True)
        if os.path.exists(self.sound_path):
            return

        sample_rate = 44100
        duration = 0.5
        freq = 880.0
        with wave.open(self.sound_path, "w") as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)
            for i in range(int(sample_rate * duration)):
                value = int(32767.0 * 0.5 * math.sin(2.0 * math.pi * freq * i / sample_rate))
                wav_file.writeframes(struct.pack("<h", value))

    def start(self):
        if not self.is_playing:
            self.sound.play(loops=-1)
            self.is_playing = True

    def stop(self):
        if self.is_playing:
            self.sound.stop()
            self.is_playing = False