# Git Lecture Project

이 프로젝트는 Git과 GitHub 사용법을 학습하기 위한 프로젝트입니다.

## 프로젝트 설명

이 프로젝트는 Git 버전 관리 시스템과 GitHub 플랫폼의 기본적인 사용법을 익히기 위해 만들어졌습니다.

## 시작하기

### 사전 요구사항

- Python 3.7 이상
- Git

### 설치

1. 저장소를 클론합니다:
```bash
git clone <repository-url>
cd git-lecture
```

2. 가상환경을 생성하고 활성화합니다:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 또는
venv\Scripts\activate     # Windows
```

3. 필요한 패키지를 설치합니다:
```bash
pip install -r requirements.txt
```

### 실행

```bash
python main.py
```

## 프로젝트 구조

```
git-lecture/
├── .gitignore          # Git 무시 파일 목록
├── README.md          # 프로젝트 설명서
├── requirements.txt   # Python 패키지 의존성
├── main.py           # 메인 실행 파일
└── venv/             # 가상환경 (생성 후)
```

## 학습 목표

- Git 기본 명령어 사용법
- GitHub 저장소 관리
- 브랜치와 머지 작업
- 협업 워크플로우

## 기여하기

1. 이 저장소를 포크합니다
2. 새로운 브랜치를 생성합니다 (`git checkout -b feature/새기능`)
3. 변경사항을 커밋합니다 (`git commit -am '새 기능 추가'`)
4. 브랜치에 푸시합니다 (`git push origin feature/새기능`)
5. Pull Request를 생성합니다

## 라이선스

이 프로젝트는 MIT 라이선스 하에 있습니다.
