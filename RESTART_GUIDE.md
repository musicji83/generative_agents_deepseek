# 🔧 시뮬레이션 재시작 가이드

## 🎯 방금 발생한 문제 해결 완료!

### 문제:
1. DeepSeek API가 embedding을 지원하지 않아서 404 에러 발생
2. debug 변수가 정의되지 않아서 NameError 발생

### 해결:
1. embedding 함수를 수정하여 해시 기반 대체 방법 사용 ✅
2. plan.py 파일에 `debug = False` 추가 ✅

---

## 🚀 다시 실행하기

### 터미널 1 (Django 서버) - 이미 실행 중이면 그대로 두기:
```bash
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/environment/frontend_server
python manage.py runserver
```

### 터미널 2 (시뮬레이션) - 새로 시작:
```bash
# Ctrl+C로 먼저 종료 후
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/reverie/backend_server
python reverie.py
```

### 입력할 내용:
```
Enter the name of the forked simulation: base_the_ville_isabella_maria_klaus
Enter the name of the new simulation: test1
Enter option: run 10
```

---

## ⚠️ 주의사항

### 첫 번째 입력 실수 방지:
```
Enter the name of the forked simulation:
❌ 엔터만 치면 안됨!
✅ base_the_ville_isabella_maria_klaus 입력 후 엔터

Enter the name of the new simulation:
❌ 엔터만 치면 안됨!
✅ test1 (또는 원하는 이름) 입력 후 엔터
```

### 시뮬레이션 선택:
- **초보자**: `base_the_ville_isabella_maria_klaus` (3인)
- **경험자**: `base_the_ville_n25` (25인, 더 많은 API 비용)

---

## 📊 정상 작동 확인

터미널 2에서 이런 메시지가 나오면 성공:
```
📊 Tokens used - Prompt: XXX, Completion: XXX
✅ Response received: [에이전트 행동]
⏰ Game time: 8:00 AM
Step 1/10 completed
```

---

## 🛑 문제가 계속되면?

### 1. 깨끗한 재시작:
```bash
# 모든 터미널 종료 (Ctrl+C)
# 임시 파일 삭제
rm -rf /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/environment/frontend_server/temp_storage/*

# 다시 시작
```

### 2. API 키 확인:
```bash
cat /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/.env
# DEEPSEEK_API_KEY가 올바른지 확인
```

### 3. 간단한 테스트:
```bash
python /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/test_deepseek.py
```

---

## ✅ 예상 결과

10 스텝 실행 후:
- Isabella가 카페를 열기 시작
- Maria가 기상
- Klaus가 도서관으로 출발
- 브라우저에서 움직임 확인 가능

**예상 비용**: 10 steps = 약 $0.01 (DeepSeek)