# 🚀 강의록 사진집 생성기 웹앱

PDF를 드래그 앤 드롭하면 자동으로 강의록 사진집을 생성하는 Flask 웹앱입니다.

## 📁 파일 구조

```
lecture_photobook_web/
├── app.py                      # Flask 메인 서버
├── lecture_photobook.py        # 기존 처리 로직 (같은 폴더에 있어야 함!)
└── templates/
    └── index.html              # 웹 UI
```

## ⚙️ 설치

```bash
pip install flask PyMuPDF anthropic
```

## 🚀 실행 방법

### 1. 파일 배치
```
C:\Users\taeah\Downloads\lecture_photobook_web\
├── app.py
├── lecture_photobook.py  ← 기존 파일 복사!
└── templates\
    └── index.html
```

### 2. 서버 실행
```bash
cd C:\Users\taeah\Downloads\lecture_photobook_web
python app.py
```

### 3. 브라우저 열기
```
http://localhost:5000
```

### 4. PDF 드래그 앤 드롭
- PDF를 파란 영역에 드래그
- 자동으로 처리 시작
- 완료되면 사진집이 바로 화면에 표시!

## ✨ 기능

- ✅ **드래그 앤 드롭**: PDF 끌어다 놓기만 하면 OK
- ✅ **자동 실행**: 업로드 즉시 처리 시작
- ✅ **실시간 미리보기**: 결과를 바로 확인
- ✅ **이미지 삭제**: 사진 클릭/우클릭으로 삭제
- ✅ **PDF 저장**: Ctrl+P로 PDF 출력

## 🛑 종료

터미널에서 `Ctrl+C`

## 💡 팁

- API 키는 `app.py` 16번째 줄에 이미 입력되어 있음
- 최대 100MB PDF 지원
- 처리 시간: 약 30초~2분 (PDF 크기에 따라)

## 🐛 문제 해결

### "lecture_photobook 모듈을 찾을 수 없음"
→ `lecture_photobook.py`를 `app.py`와 **같은 폴더**에 복사하세요

### "포트 5000이 이미 사용 중"
→ `app.py` 마지막 줄의 `port=5000`을 `port=5001`로 변경

### 브라우저가 자동으로 안 열림
→ 수동으로 `http://localhost:5000` 접속
