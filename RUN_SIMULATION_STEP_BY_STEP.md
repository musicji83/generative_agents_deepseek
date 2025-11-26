# 🚀 Generative Agents 시뮬레이션 실행 가이드 (단계별)

## 📋 준비 사항 확인
- ✅ Conda 환경: Neuro_Agent_Accelator
- ✅ DeepSeek API 설정 완료
- ✅ 의존성 설치 완료

---

## 🖥️ 터미널 실행 단계

### 📍 Step 1: 첫 번째 터미널 열기 (Django 서버)

```bash
# 1-1. 터미널 열기 (Command + Space → "Terminal")

# 1-2. Conda 환경 활성화
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator

# 1-3. 프로젝트 디렉토리로 이동
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents

# 1-4. Django 서버 디렉토리로 이동
cd environment/frontend_server

# 1-5. Django 서버 시작
python manage.py runserver
```

**성공 메시지:**
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

⚠️ **이 터미널은 그대로 두고 새 터미널을 엽니다!**

---

### 📍 Step 2: 두 번째 터미널 열기 (시뮬레이션 서버)

```bash
# 2-1. 새 터미널 열기 (Command + N 또는 Command + T)

# 2-2. Conda 환경 활성화
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator

# 2-3. 프로젝트 디렉토리로 이동
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents

# 2-4. 시뮬레이션 서버 디렉토리로 이동
cd reverie/backend_server

# 2-5. 시뮬레이션 시작
python reverie.py
```

**선택 화면이 나타납니다:**
```
Enter the name of the forked simulation:
Available simulations:
- base_the_ville_isabella_maria_klaus
- base_the_ville_n25
- July1_the_ville_isabella_maria_klaus-step-3-1
...
```

**여기서 입력:**
```
base_the_ville_isabella_maria_klaus
```
(엔터 키 누르기)

**다음 프롬프트:**
```
Enter the name of the new simulation:
```

**여기서 입력 (원하는 이름):**
```
my_first_test
```
(엔터 키 누르기)

**성공 메시지:**
```
🎯 DeepSeek API integration activated
✅ DeepSeek API configured in gpt_structure.py
...
Starting simulation: my_first_test
```

---

### 📍 Step 3: 브라우저에서 시뮬레이션 제어

**3-1. Chrome 브라우저 열기**

**3-2. 주소창에 입력:**
```
http://localhost:8000/simulator_home
```

**3-3. 화면이 로드되면:**
- 마을 지도가 보임
- 캐릭터들이 표시됨
- 하단에 명령 입력창이 있음

**3-4. 명령 입력창에 타이핑:**
```
run 100
```
(엔터 키 누르기)

**실행 중 메시지:**
```
Running 100 steps...
Step 1/100...
Step 2/100...
...
```

---

## 🎮 시뮬레이션 제어 명령어

| 명령어 | 설명 | 예시 |
|--------|------|------|
| `run [숫자]` | 지정한 스텝만큼 실행 | `run 100` (10분 게임시간) |
| `run [숫자]:[숫자]` | 지정 시간까지 실행 | `run 8:00` (오전 8시까지) |
| `pause` | 일시정지 | `pause` |
| `resume` | 재개 | `resume` |
| `save` | 현재 상태 저장 | `save` |
| `exit` | 종료 | `exit` |

---

## 👀 관찰 방법

### 화면에서 보이는 것:
1. **캐릭터 위치**: 지도에서 아이콘으로 표시
2. **현재 행동**: 캐릭터 클릭하면 상태 표시
3. **시간**: 우측 상단에 게임 내 시간 표시

### 구체적 관찰:
- **Isabella (I)**: 카페에서 ☕ 아이콘
- **Maria (M)**: 기숙사 → 카페로 이동
- **Klaus (K)**: 도서관에서 📚 아이콘

### 대화 보기:
캐릭터가 만나면 💬 아이콘이 표시되고,
클릭하면 대화 내용을 볼 수 있습니다.

---

## 🛠️ 문제 해결

### Q: "connection refused" 오류
```bash
# Django 서버가 실행 중인지 확인
# 첫 번째 터미널에서 서버가 실행 중이어야 함
```

### Q: 화면이 안 움직임
```bash
# 두 번째 터미널 확인
# DeepSeek API 호출 중일 수 있음 (몇 초 대기)
```

### Q: "DeepSeek API ERROR"
```bash
# API 키 확인
cat /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/.env
# DEEPSEEK_API_KEY가 올바른지 확인
```

---

## 📊 실시간 모니터링

### 터미널 2 (시뮬레이션 서버)에서 보이는 정보:
```
📊 Tokens used - Prompt: 523, Completion: 187, Total: 710
✅ Response received: Isabella opens the cafe...
⏰ Game time: 8:00 AM
💬 Isabella → Maria: "Good morning! The usual coffee?"
```

### 비용 추적:
- 각 API 호출마다 토큰 사용량 표시
- 100 스텝 ≈ 10,000 토큰 ≈ $0.05-0.10

---

## 🔴 종료 방법

### 1. 브라우저에서:
```
exit
```

### 2. 터미널에서:
- **터미널 2**: `Ctrl + C` (시뮬레이션 종료)
- **터미널 1**: `Ctrl + C` (Django 서버 종료)

### 3. Conda 환경 비활성화:
```bash
conda deactivate
```

---

## 📝 전체 과정 요약 (복사해서 사용)

### 터미널 1:
```bash
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/environment/frontend_server
python manage.py runserver
```

### 터미널 2:
```bash
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/reverie/backend_server
python reverie.py
# 입력: base_the_ville_isabella_maria_klaus
# 입력: my_test_1
```

### 브라우저:
```
http://localhost:8000/simulator_home
명령: run 100
```

---

## ✨ 첫 실행 체크리스트

- [ ] Django 서버 실행 중 (터미널 1)
- [ ] 시뮬레이션 서버 실행 중 (터미널 2)
- [ ] 브라우저에서 지도 보임
- [ ] run 100 명령 실행
- [ ] 캐릭터들이 움직이기 시작
- [ ] 5분 후 결과 확인

성공! 🎉