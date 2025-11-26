# 🤖 Claude Code로 시뮬레이션 자동 제어

## ✅ 이제 가능한 것:

Claude Code가 **터미널 입력 없이** 시뮬레이션을 완전히 제어할 수 있습니다!

---

## 🚀 사용 방법

### 방법 1: 자동화 스크립트

```bash
./run_auto_simulation.sh [origin] [target] "run [steps]"
```

**예시:**
```bash
./run_auto_simulation.sh base_the_ville_isabella_maria_klaus my_auto_sim "run 10"
```

---

### 방법 2: Python 직접 실행

```bash
cd reverie/backend_server
python reverie.py <origin> <target> "run <steps>"
```

**예시:**
```bash
python reverie.py base_the_ville_isabella_maria_klaus test_sim "run 5"
```

---

## 📋 CLI 인자 설명

1. **origin**: 복사할 기본 시뮬레이션 이름
   - `base_the_ville_isabella_maria_klaus` (기본 3인 시나리오)
   - `base_the_ville_n25` (25명 시나리오)

2. **target**: 새 시뮬레이션 이름 (고유해야 함)
   - `my_sim_001`, `test_run`, `experiment_1` 등

3. **command**: 실행 명령
   - `"run 10"` - 10 스텝 실행
   - `"run 100"` - 100 스텝 실행

---

## 🎮 Claude Code에서 사용 예시

```python
# Bash tool 사용
cd /path/to/generative_agents
./run_auto_simulation.sh base_the_ville_isabella_maria_klaus \
    claude_sim_$(date +%Y%m%d) \
    "run 50"
```

---

## 💡 이전 방식과의 차이

### ❌ 이전 (수동 입력 필요):
```bash
python reverie.py
# 입력 대기: Enter the name of the forked simulation:
base_the_ville_isabella_maria_klaus
# 입력 대기: Enter the name of the new simulation:
my_sim
# 입력 대기: Enter option:
run 10
```

### ✅ 현재 (완전 자동화):
```bash
python reverie.py base_the_ville_isabella_maria_klaus my_sim "run 10"
# 모든 입력이 자동으로 처리됨!
```

---

## 🔧 코드 수정 내역

### reverie.py (lines 609-645):
- CLI 인자 감지 및 파싱
- 3번째 인자로 명령 직접 실행
- 인터랙티브 모드 유지 (인자 없을 때)

### run_auto_simulation.sh:
- Conda 환경 자동 활성화
- Python 캐시 자동 정리
- CLI 인자로 시뮬레이션 실행

---

## 🎉 결과

이제 Claude Code가:
- ✅ 시뮬레이션을 완전히 자동으로 시작
- ✅ 입력 없이 실행
- ✅ 결과를 모니터링
- ✅ 여러 시뮬레이션을 병렬로 실행 가능

**인터랙티브 세션 제어 불필요!** 🚀
