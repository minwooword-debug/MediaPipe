# 🎯 MediaPipe 실습 프로젝트

> 국립한경대학교 ICT 로봇기계공학부  
> **공학설계입문 / 인공지능 기초 실습**

---

## 📚 프로젝트 소개

이 프로젝트는 **Google MediaPipe**를 이용하여  
- ✋ 손 인식 (Hand Detection)  
- 😃 얼굴 인식 (Face Detection)  
- 🪞 이미지 분할 (Selfie Segmentation)  
을 실습하는 예제입니다.  

MediaPipe는 **CPU만으로도 실시간 AI 비전 기능**을 구현할 수 있는  
Google의 오픈소스 머신러닝 프레임워크입니다.

---

## 🧩 주요 기능

| 파일명 | 기능 설명 |
|--------|------------|
| `hand_detector.py` | MediaPipe로 손을 감지하고 21개 랜드마크를 시각화 |
| `face_detector.py` | MediaPipe로 얼굴을 감지하고 얼굴 위치를 표시 |
| `selfie_segmentation.py` | 인물과 배경을 분리하고 배경을 블러 처리 |
| `requirements.txt` | 프로젝트 실행에 필요한 패키지 목록 |
