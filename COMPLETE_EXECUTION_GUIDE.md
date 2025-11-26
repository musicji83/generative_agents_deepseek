# 🚀 Generative Agents 완전 실행 가이드

## 📋 목차
1. [빠른 시작 (터미널 1개)](#빠른-시작-터미널-1개)
2. [완전 실행 (터미널 2개 + 브라우저)](#완전-실행-터미널-2개--브라우저)
3. [예상 결과](#예상-결과)
4. [문제 해결](#문제-해결)

---

## 🎯 빠른 시작 (터미널 1개)

**가장 간단한 방법 - 시뮬레이션만 실행**

### Step 1: 터미널 열기
```bash
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents
```

### Step 2: 스크립트 실행
```bash
./start_simulation.sh
```

### Step 3: 프롬프트에 입력
```
Enter the name of the forked simulation: base_the_ville_isabella_maria_klaus
Enter the name of the new simulation: my_test_sim
Enter option: run 10
```

### Step 4: 결과 확인
터미널에서 에이전트들의 행동을 텍스트로 확인합니다.

---

## 🎮 완전 실행 (터미널 2개 + 브라우저)

**시각적 인터페이스로 에이전트 움직임 보기**

### 📍 터미널 1: Django 웹 서버

#### 1-1. 터미널 열기 (Command + T 또는 새 탭)

#### 1-2. 다음 명령어 입력:
```bash
# Conda 환경 활성화
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator

# Django 서버 디렉토리로 이동
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/environment/frontend_server

# Django 서버 시작
python manage.py runserver
```

#### 1-3. 성공 메시지 확인:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

⚠️ **이 터미널은 그대로 두세요!** (서버 실행 중)

---

### 📍 터미널 2: 시뮬레이션 서버

#### 2-1. 새 터미널 열기 (Command + N 또는 새 창)

#### 2-2. 프로젝트 디렉토리로 이동:
```bash
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents
```

#### 2-3. 시뮬레이션 시작:
```bash
./start_simulation.sh
```

#### 2-4. 프롬프트에 순서대로 입력:

**첫 번째 질문:**
```
Enter the name of the forked simulation:
```
**입력:** `base_the_ville_isabella_maria_klaus`

**두 번째 질문:**
```
Enter the name of the new simulation:
```
**입력:** `my_sim_001` (또는 원하는 고유한 이름)

**세 번째 질문:**
```
Enter option:
```
**입력:** `run 10` (또는 원하는 스텝 수)

---

### 🌐 브라우저: 시각적 확인

#### 3-1. Chrome 브라우저 열기

#### 3-2. 주소창에 입력:
```
http://localhost:8000/simulator_home
```

#### 3-3. 화면 설명:
- 🗺️ **지도**: The Ville 마을 전체 조감도
- 👤 **에이전트**: Isabella (I), Maria (M), Klaus (K)
- ⏰ **시간**: 우측 상단에 게임 시간 표시
- 💬 **명령창**: 하단에 명령어 입력

#### 3-4. 브라우저 명령어 (선택):
```
run 100    # 100 스텝 실행
pause      # 일시정지
resume     # 재개
save       # 현재 상태 저장
exit       # 종료
```

---

## 📊 예상 결과

### ✅ 터미널 1 (Django 서버):
```
✅ Utils configuration loaded successfully!
📍 Using DeepSeek API at: https://api.deepseek.com
🤖 Model: deepseek-chat
...
Starting development server at http://127.0.0.1:8000/
```

### ✅ 터미널 2 (시뮬레이션):
```
🧹 Cleaning Python cache...
🔄 Activating conda environment...
🚀 Starting simulation...
...
Step 1/10 completed
⏰ Game time: 8:00 AM
📍 Isabella Rodriguez: Opening Hobbs Cafe and preparing for the day
📍 Maria Lopez: Sleeping in her dorm room
📍 Klaus Mueller: Getting ready for the day in his apartment

Step 2/10 completed
⏰ Game time: 8:10 AM
📍 Isabella Rodriguez: Greeting the first customers at the cafe counter
📍 Maria Lopez: Still sleeping
📍 Klaus Mueller: Having breakfast and reading the news
...
```

### ✅ 브라우저:
- 지도에서 에이전트들이 이동하는 것을 시각적으로 확인
- 에이전트 클릭 시 현재 행동과 상태 표시
- 실시간으로 위치 업데이트

---

## 🚨 문제 해결

### 1️⃣ "FileExistsError: File exists"
**원인**: 같은 이름의 시뮬레이션이 이미 존재

**해결**:
```bash
# 방법 1: 다른 이름 사용
Enter the name of the new simulation: my_sim_002

# 방법 2: 기존 폴더 삭제
rm -rf environment/frontend_server/storage/my_sim_001
```

### 2️⃣ "IndexError: list index out of range"
**원인**: 파싱 오류 (이미 수정됨)

**해결**:
```bash
# 캐시 정리 후 재실행
find . -name "*.pyc" -delete
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
./start_simulation.sh
```

### 3️⃣ "NameError: name 'debug' is not defined"
**원인**: debug 변수 누락 (이미 수정됨)

**해결**: 이미 `plan.py`와 `run_gpt_prompt.py`에 추가됨

### 4️⃣ "DeepSeek API ERROR"
**원인**: API 키 문제 또는 네트워크 오류

**해결**:
```bash
# API 키 확인
cat /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/.env | grep DEEPSEEK

# 네트워크 확인
ping api.deepseek.com
```

### 5️⃣ 브라우저 페이지가 로드되지 않음
**원인**: Django 서버 미실행

**해결**:
```bash
# 터미널 1에서 Django 서버가 실행 중인지 확인
# "Starting development server..." 메시지가 있어야 함
```

### 6️⃣ "connection refused" 오류
**원인**: Django 서버와 시뮬레이션 서버 연결 문제

**해결**:
```bash
# 1. 터미널 1에서 Django 서버 종료 (Ctrl+C)
# 2. 터미널 2에서 시뮬레이션 종료 (Ctrl+C)
# 3. 순서대로 다시 시작:
#    - 먼저 Django 서버 (터미널 1)
#    - 그 다음 시뮬레이션 (터미널 2)
```

---

## 🛑 종료 방법

### 정상 종료:
1. **터미널 2**: `Ctrl + C` (시뮬레이션 종료)
2. **터미널 1**: `Ctrl + C` (Django 서버 종료)
3. **브라우저**: 탭 닫기

### Conda 환경 비활성화:
```bash
conda deactivate
```

---

## 💡 추가 팁

### 시뮬레이션 이름 규칙:
- ✅ `my_test_001`, `demo_nov21`, `sim_morning`
- ❌ `test-sim` (하이픈 피하기), `sim 01` (공백 피하기)

### 스텝 수 가이드:
- **10 스텝**: 테스트용 (게임 시간 ~10분)
- **100 스텝**: 짧은 데모 (게임 시간 ~1.5시간)
- **720 스텝**: 반나절 (게임 시간 ~12시간)
- **1440 스텝**: 하루 (게임 시간 ~24시간)

### API 비용 예상 (DeepSeek):
- 10 스텝: ~$0.01
- 100 스텝: ~$0.10
- 1440 스텝: ~$1.00

---

## 📚 관련 파일

- `RESTART_GUIDE.md`: 재시작 가이드
- `PROBLEM_SOLVED.md`: 해결된 문제 목록
- `PARSING_FIX.md`: 파싱 오류 해결
- `DEFAULT_SIMULATION_GUIDE.md`: 기본 시뮬레이션 설명
- `RUN_SIMULATION_STEP_BY_STEP.md`: 단계별 실행 가이드

---

## ✨ 성공 체크리스트

- [ ] Django 서버 실행 중 (터미널 1)
- [ ] 시뮬레이션 실행 중 (터미널 2)
- [ ] "Step 1/10 completed" 메시지 확인
- [ ] 에이전트 행동이 출력됨
- [ ] (선택) 브라우저에서 지도 확인

모든 항목이 체크되면 성공! 🎉