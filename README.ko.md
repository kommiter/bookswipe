# bookswipe

[English](README.md) | 한국어

![python](https://img.shields.io/badge/python-3.12-blue)
![platform](https://img.shields.io/badge/platform-macOS-lightgrey)
![camera](https://img.shields.io/badge/input-webcam-green)
![license](https://img.shields.io/badge/license-MIT-yellow)

웹캠만으로 책장을 넘기는 핸즈프리 페이지 터너입니다.

**손을 스와이프하세요. 페이지를 넘기세요. 계속 읽으세요.**

![Bookswipe 미리보기](preview.png)

[빠른 시작](#빠른-시작) · [제스처](#제스처) · [권한 설정](#macos-권한-설정) · [문제 해결](#문제-해결)

---

## Bookswipe란?

Bookswipe는 웹캠으로 손 스와이프를 감지하고 키보드 방향키를 입력해주는 작은 Python 앱입니다.

간단한 핸즈프리 독서를 위해 만들었습니다.

- **오른손을 왼쪽으로** 스와이프 → `오른쪽 방향키` 입력
- **왼손을 오른쪽으로** 스와이프 → `왼쪽 방향키` 입력
- `ESC` 입력 → 종료

계정도, 서버도, 복잡한 설정 화면도 없습니다. Python 파일 하나면 됩니다.

## 빠른 시작

### Step 1: 프로젝트 열기

이미 프로젝트가 로컬에 있다면:

```bash
cd /Users/hani/Projects/bookswipe
```

다른 위치에 다운로드했다면:

```bash
cd path/to/bookswipe
```

### Step 2: Python 확인

```bash
python3.12 --version
```

Python `3.12`를 권장하며, 이 버전에서 테스트했습니다. `requirements.txt`의 의존성 버전은 실제로 동작 확인한 Python `3.12.13` 환경을 기준으로 고정했습니다.

macOS에 Python이 없다면 Homebrew로 설치할 수 있습니다.

```bash
brew install python@3.12
```

### Step 3: 가상환경 만들기

```bash
python3.12 -m venv .venv
```

### Step 4: 가상환경 활성화

```bash
source .venv/bin/activate
```

정상적으로 활성화되면 터미널 프롬프트 앞에 `(.venv)`가 표시됩니다.

### Step 5: 의존성 설치

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 6: Bookswipe 실행

```bash
python main.py
```

끝입니다. 카메라 창이 열리면 준비 완료입니다.

## 제스처

| 제스처 | 결과 |
| --- | --- |
| 오른손을 왼쪽으로 스와이프 | `오른쪽 방향키` 입력 |
| 왼손을 오른쪽으로 스와이프 | `왼쪽 방향키` 입력 |
| 카메라 창에서 `ESC` 입력 | 앱 종료 |

팁: 손이 웹캠에 잘 보이도록 하고, 좌우 방향으로 명확하게 스와이프하세요.

## macOS 권한 설정

Bookswipe는 웹캠을 사용하고 키보드 입력을 보내기 때문에 macOS 권한 2개가 필요합니다.

### 카메라

아래 경로를 여세요.

```text
시스템 설정 > 개인정보 보호 및 보안 > 카메라
```

`python main.py`를 실행하는 앱을 허용하세요.

주요 예시:

- Cursor
- VSCode
- Terminal
- iTerm

### 손쉬운 사용

아래 경로를 여세요.

```text
시스템 설정 > 개인정보 보호 및 보안 > 손쉬운 사용
```

`python main.py`를 실행하는 앱을 허용하세요.

주요 예시:

- Cursor
- VSCode
- Terminal
- iTerm

권한을 바꾼 뒤에는 터미널이나 에디터를 완전히 종료했다가 다시 여는 것이 좋습니다.

### iPhone 연속성 카메라

맥북 카메라 대신 iPhone 카메라가 열린다면 macOS가 iPhone의 연속성 카메라를 기본 웹캠처럼 선택한 상태입니다.

맥북 내장 카메라를 사용하려면 iPhone에서 연속성 카메라를 끄세요.

```text
iPhone 설정 > 일반 > AirPlay 및 연속성 > 연속성 카메라
```

설정을 바꾼 뒤에는 Cursor, VSCode, Terminal, iTerm 등을 완전히 종료하고 다시 실행하세요.

## 나중에 다시 실행하기

최초 설정이 끝난 뒤에는 아래 명령만 실행하면 됩니다.

```bash
cd path/to/bookswipe
source .venv/bin/activate
python main.py
```

## 문제 해결

### 카메라 창이 열리지 않는 경우

macOS 카메라 권한을 확인하세요.

```text
시스템 설정 > 개인정보 보호 및 보안 > 카메라
```

카메라를 이미 사용 중인 다른 앱도 종료하세요.

### 손은 인식되는데 방향키가 동작하지 않는 경우

macOS 손쉬운 사용 권한을 확인하세요.

```text
시스템 설정 > 개인정보 보호 및 보안 > 손쉬운 사용
```

그다음 Cursor, VSCode, Terminal, iTerm 등을 완전히 종료하고 다시 여세요.

### `ModuleNotFoundError`

가상환경이 활성화되지 않았거나 의존성이 설치되지 않았을 가능성이 큽니다.

```bash
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

### `zsh: command not found: python`

`python3.12`를 직접 사용하세요.

```bash
python3.12 main.py
```

또는 가상환경을 먼저 활성화하세요.

```bash
source .venv/bin/activate
python main.py
```

## 작동 방식

Bookswipe는 다음 패키지를 사용합니다.

- `opencv-python`: 웹캠 프레임을 읽습니다.
- `mediapipe`: 손을 감지합니다.
- `pyautogui`: 방향키를 입력합니다.

앱은 각 손의 가로 위치를 짧게 기록합니다. 움직임이 스와이프 기준을 넘으면 해당 방향키를 입력하고 `sound.wav`를 재생합니다.

## 프로젝트 구조

```text
bookswipe/
├── main.py
├── sound.wav
├── requirements.txt
├── README.md
└── README.ko.md
```

하나의 파일이 앱을 실행하고, README 파일들이 실행 방법을 설명합니다.
