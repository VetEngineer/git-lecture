#!/usr/bin/env python3
"""
Git Lecture Project - 메인 실행 파일

이 파일은 Git과 GitHub 학습을 위한 기본적인 Python 프로젝트의 시작점입니다.
"""

import sys
import os
from datetime import datetime

def print_hello():
    print("Hello, World!")
  

def main():
    """메인 함수"""
    print("=" * 50)
    print("Git Lecture Project에 오신 것을 환영합니다!")
    print("=" * 50)
    
    # 현재 시간 출력
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"현재 시간: {current_time}")
    
    # Python 버전 정보
    print(f"Python 버전: {sys.version}")
    
    # 현재 작업 디렉토리
    print(f"작업 디렉토리: {os.getcwd()}")
    
    print("\n이 프로젝트는 Git과 GitHub 학습을 위한 것입니다.")
    print("다음 단계를 따라해보세요:")
    print("1. git init - Git 저장소 초기화")
    print("2. git add . - 파일들을 스테이징 영역에 추가")
    print("3. git commit -m 'Initial commit' - 첫 커밋 생성")
    print("4. GitHub에서 새 저장소 생성")
    print("5. git remote add origin <repository-url> - 원격 저장소 연결")
    print("6. git push -u origin main - 코드를 GitHub에 푸시")
    
    print("\n프로젝트 구조:")
    print("├── .gitignore          # Git 무시 파일 목록")
    print("├── README.md          # 프로젝트 설명서")
    print("├── requirements.txt   # Python 패키지 의존성")
    print("└── main.py           # 메인 실행 파일 (현재 파일)")
    
    print("\n행운을 빕니다! 🚀")


if __name__ == "__main__":
    main()


# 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
