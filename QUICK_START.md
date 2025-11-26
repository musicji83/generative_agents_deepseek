# ⚡ 초간단 실행 가이드

## 🎯 옵션 1: 텍스트만 보기 (가장 간단)

### 터미널 열고 실행:
```bash
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents
./start_simulation.sh
```

### 순서대로 입력:
```
base_the_ville_isabella_maria_klaus
my_sim_001
run 10
```

**끝!** 터미널에서 에이전트 행동 확인

---

## 🎮 옵션 2: 브라우저로 보기 (시각적)

### 터미널 1 (Django 서버):
```bash
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/environment/frontend_server
python manage.py runserver
```

### 터미널 2 (시뮬레이션):
```bash
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents
./start_simulation.sh
```
입력: `base_the_ville_isabella_maria_klaus` → `my_sim_002` → `run 10`

### 브라우저:
```
http://localhost:8000/simulator_home
```

**끝!** 지도에서 에이전트 움직임 확인

---

## 🔥 복사해서 붙여넣기

### 터미널 1 (웹 서버):
```bash
source ~/miniconda3/etc/profile.d/conda.sh && conda activate Neuro_Agent_Accelator && cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/environment/frontend_server && python manage.py runserver
```

### 터미널 2 (시뮬레이션):
```bash
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents && ./start_simulation.sh
```

---

## 🚨 문제 발생 시

### 에러가 나면:
```bash
# 캐시 정리 후 재시도
find . -name "*.pyc" -delete
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
./start_simulation.sh
```

### 폴더 이미 존재:
```bash
# 다른 이름 사용
my_sim_003  # 숫자 바꾸기
```

---

## ✅ 성공 신호

```
Step 1/10 completed
⏰ Game time: 8:00 AM
📍 Isabella Rodriguez: Opening Hobbs Cafe...
📍 Maria Lopez: Sleeping...
📍 Klaus Mueller: Getting ready...
```

이것만 보이면 성공! 🎉