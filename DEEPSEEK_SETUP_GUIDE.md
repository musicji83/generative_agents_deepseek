# 🚀 Generative Agents with DeepSeek API - Setup Complete!

## ✅ 설정 완료 상태

### 1. 환경 구성
- **Conda Environment**: `Neuro_Agent_Accelator` (Python 3.9.12)
- **API Provider**: DeepSeek (OpenAI 대신)
- **Model**: `deepseek-chat` (DeepSeek-V3.2-Exp 지원)
- **API Endpoint**: https://api.deepseek.com
- **모든 의존성 설치 완료**

### 2. 수정된 파일들
- ✅ `utils.py` - DeepSeek API 키 및 설정
- ✅ `deepseek_wrapper.py` - DeepSeek API 래퍼 생성
- ✅ `gpt_structure.py` - OpenAI → DeepSeek 변경
- ✅ `reverie.py` - DeepSeek 래퍼 임포트

### 3. 테스트 결과
- ✅ API 연결 성공
- ✅ 간단한 프롬프트 테스트 통과
- ✅ Safe generate response 테스트 통과

---

## 🎮 시뮬레이션 실행 방법

### Step 1: 환경 활성화
```bash
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator
```

### Step 2: Django 서버 시작 (터미널 1)
```bash
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents
cd environment/frontend_server
python manage.py runserver
```
서버가 http://localhost:8000 에서 실행됩니다.

### Step 3: 시뮬레이션 서버 시작 (터미널 2)
```bash
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents
cd reverie/backend_server
python reverie.py
```

프롬프트가 나타나면 다음 중 하나 선택:
- `base_the_ville_isabella_maria_klaus` (3 agents - 테스트용 권장)
- `base_the_ville_n25` (25 agents - 더 많은 API 비용)

### Step 4: 브라우저에서 시뮬레이션 접속
1. Chrome 브라우저 열기 (Firefox는 버그 가능)
2. http://localhost:8000/simulator_home 접속
3. 명령어 입력: `run 100` (100 스텝 실행)

---

## 💰 비용 예측 (DeepSeek API)

DeepSeek API는 OpenAI보다 저렴합니다:
- **Input**: $0.14 / 1M tokens (GPT-3.5 대비 ~14x 저렴)
- **Output**: $0.28 / 1M tokens

### 예상 비용:
| 시나리오 | Agents | 시간 | DeepSeek 예상 비용 |
|----------|--------|------|-------------------|
| 테스트 | 3 | 100 steps | $0.05-0.10 |
| 소규모 | 3 | 4시간 | $0.20-0.50 |
| 중규모 | 10 | 1일 | $2-5 |
| 대규모 | 25 | 2일 | $10-30 |

**참고**: OpenAI 대비 약 10-15배 저렴!

---

## 🔧 커스터마이징

### 1. 프롬프트 조정
`utils.py`에서 `model_params` 수정:
```python
model_params = {
    "model": "deepseek-chat",
    "temperature": 0.9,  # 0.0-1.0 (창의성)
    "max_tokens": 2000,  # 최대 생성 토큰
    "top_p": 0.95,       # 다양성
}
```

### 2. 새로운 에이전트 추가
`environment/frontend_server/storage/` 폴더에서 에이전트 프로필 수정

### 3. 시뮬레이션 시간 조정
`reverie.py`에서 시간 스텝 설정 변경

---

## ⚠️ 주의사항

1. **API 속도 제한**: DeepSeek은 분당 요청 제한이 있음
2. **응답 형식**: DeepSeek은 때때로 JSON 형식을 잘못 생성할 수 있음
3. **비용 모니터링**: 장시간 시뮬레이션은 비용이 누적됨
4. **브라우저**: Chrome 또는 Safari 사용 권장

---

## 🐛 문제 해결

### 1. "DeepSeek API ERROR" 발생 시:
- API 키 확인: `.env` 파일의 `DEEPSEEK_API_KEY`
- API 잔액 확인: https://platform.deepseek.com
- 인터넷 연결 확인

### 2. Django 서버 오류:
```bash
python manage.py migrate  # 데이터베이스 초기화
```

### 3. Import 오류:
```bash
conda activate Neuro_Agent_Accelator
pip install -r requirements.txt  # 의존성 재설치
```

### 4. 메모리 부족:
- Agent 수 줄이기 (25 → 3)
- max_tokens 줄이기 (2000 → 1000)

---

## 📊 모니터링

### API 사용량 확인:
- DeepSeek Dashboard: https://platform.deepseek.com/usage
- 터미널에서 토큰 사용량이 출력됨

### 시뮬레이션 저장:
- 자동 저장: `reverie/backend_server/storage/`
- 수동 저장: 시뮬레이션 중 `save` 명령어

---

## 🎯 다음 단계

1. **기본 테스트**: 3-agent 시뮬레이션 100 스텝 실행
2. **관찰**: 에이전트 행동 패턴 분석
3. **커스터마이징**: 새로운 시나리오 생성
4. **확장**: Agent 수 증가, 시간 연장

---

## 📚 유용한 리소스

- **논문**: https://arxiv.org/abs/2304.03442
- **GitHub**: https://github.com/joonspk-research/generative_agents
- **DeepSeek API 문서**: https://api-docs.deepseek.com
- **분석 보고서**: `MD/generative_agents_feasibility_analysis.md`

---

## 🎉 설정 완료!

모든 설정이 완료되었습니다. 이제 DeepSeek API를 사용하여 Generative Agents를 실행할 수 있습니다!

**예상 절감**: OpenAI 대비 90% 이상 비용 절감!

질문이나 문제가 있으면 언제든 문의하세요! 🚀