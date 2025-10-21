#!/usr/bin/env python
# -*- coding: utf-8 -*-

import cv2
import mediapipe as mp

# =========================================
# 🧩 Mediapipe 초기화
# =========================================
mp_face = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

face_detection = mp_face.FaceDetection(
    model_selection=0,          # 0: 근거리, 1: 원거리
    min_detection_confidence=0.5
)

# =========================================
# 📸 카메라 연결
# =========================================
# cap = cv2.VideoCapture(0)              # 기본 카메라 사용
cap = cv2.VideoCapture("face.mp4")      # 동영상 파일 사용 시

print("📷 얼굴 감지 시작 — ESC를 눌러 종료합니다.")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("⚠️ 프레임을 읽지 못했습니다. 카메라 연결을 확인하세요.")
        break

    # 좌우 반전 (셀카 뷰)
    image = cv2.flip(image, 1)

    # BGR → RGB 변환
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # 얼굴 감지 수행
    results = face_detection.process(image_rgb)

    # 😃 얼굴 박스 표시
    if results.detections:
        for detection in results.detections:
            mp_drawing.draw_detection(image, detection)

    # 화면 표시
    cv2.imshow('😃 MediaPipe Face Detector', image)

    # ESC 키로 종료
    if cv2.waitKey(5) & 0xFF == 27:
        print("👋 종료합니다.")
        break

# =========================================
# 🔚 종료 처리
# =========================================
cap.release()
cv2.destroyAllWindows()
