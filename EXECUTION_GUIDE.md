# 🚀 시뮬레이션 실행 가이드 (검증 완료)

## ✅ 사전 검증 완료
- ✅ `start_simulation.sh` 스크립트 실행 권한 확인
- ✅ Python 캐시 정리 완료
- ✅ DeepSeek API 키 설정 확인
- ✅ Conda 환경 준비 완료

---

## 📋 실행 단계별 가이드

### Step 1: 터미널에서 스크립트 실행
```bash
./start_simulation.sh
```

### Step 2: 예상 출력
```
🧹 Cleaning Python cache...
🔄 Activating conda environment...
🚀 Starting simulation...
✅ Utils configuration loaded successfully!
📍 Using DeepSeek API at: https://api.deepseek.com
🤖 Model: deepseek-chat
📂 Environment directory: /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/environment/frontend_server
🚀 DeepSeek API wrapper initialized
✅ DeepSeek API wrapper loaded and OpenAI compatibility patched
✅ DeepSeek API configured in gpt_structure.py
🎯 DeepSeek API integration activated
```

### Step 3: 첫 번째 입력 (기존 시뮬레이션 선택)
```
Enter the name of the forked simulation: base_the_ville_isabella_maria_klaus
```
⚠️ **정확히 입력하세요**: `base_the_ville_isabella_maria_klaus`

### Step 4: 두 번째 입력 (새 시뮬레이션 이름)
```
Enter the name of the new simulation: my_test_sim
```
💡 **추천 이름들** (중복 방지):
- `my_test_sim`
- `demo_nov21`
- `sim_001`
- 또는 원하는 고유한 이름

### Step 5: 세 번째 입력 (실행 옵션)
```
Note: The agents in this simulation package are computational
constructs powered by generative agents architecture and LLM. We
clarify that these agents lack human-like agency, consciousness,
and independent decision-making.
---
Enter option: run 10
```

---

## 🎬 정상 작동 시 예상 출력

```
Starting simulation...
Generating daily plans for Isabella...
Generating daily plans for Maria...
Generating daily plans for Klaus...

Step 1/10:
⏰ Game time: 6:00 AM
📍 Isabella: Waking up at her apartment
📍 Maria: Still sleeping in dorm
📍 Klaus: Getting ready in his room

Step 2/10:
⏰ Game time: 6:10 AM
📍 Isabella: Morning routine
📍 Maria: Still sleeping
📍 Klaus: Having breakfast
...
```

---

## 🚨 오류 발생 시 대응

### 1. "FileExistsError"가 나온다면:
```bash
# 다른 이름 사용하기
Enter the name of the new simulation: unique_name_123
```

### 2. "TOKEN LIMIT EXCEEDED"가 나온다면:
- 정상: API는 작동 중이나 프롬프트가 너무 김
- 해결: 계속 진행 (자동 재시도)

### 3. "DeepSeek API ERROR"가 나온다면:
```bash
# API 키 확인
cat /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/.env | grep DEEPSEEK
```

---

## 📊 모니터링 팁

### 터미널에서 확인할 것:
1. **토큰 사용량**: `📊 Tokens used - Prompt: XXX, Completion: XXX`
2. **에이전트 행동**: 각 스텝마다 에이전트들의 행동 출력
3. **게임 시간**: `⏰ Game time:` 으로 시작하는 라인

### 브라우저에서 확인 (선택사항):
1. 다른 터미널에서 Django 서버 실행
2. http://localhost:8000/simulator_home 접속
3. 시각적으로 에이전트 움직임 관찰

---

## ✨ 성공 지표

다음 중 하나라도 보이면 성공:
- ✅ "Step 1/10 completed" 메시지
- ✅ 에이전트 이름과 행동이 출력됨
- ✅ 게임 시간이 진행됨 (6:00 AM → 6:10 AM ...)
- ✅ API 응답이 정상적으로 수신됨

---

## 📝 실행 명령 요약

```bash
# 터미널에 복사-붙여넣기
./start_simulation.sh

# 순서대로 입력:
base_the_ville_isabella_maria_klaus  [엔터]
my_test_sim                          [엔터]
run 10                               [엔터]
```

---

## 🎯 예상 실행 시간
- **10 스텝**: 약 1-2분
- **100 스텝**: 약 5-10분
- **1440 스텝 (하루)**: 약 1-2시간

---

## 💰 예상 API 비용 (DeepSeek)
- **10 스텝**: ~$0.01
- **100 스텝**: ~$0.10
- **1440 스텝**: ~$1.00

모든 준비가 완료되었습니다! 🎉