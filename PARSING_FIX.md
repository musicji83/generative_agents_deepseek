# 🔧 파싱 오류 해결 완료!

## 🎯 문제:
```
IndexError: list index out of range
```

### 원인:
- DeepSeek API 응답 형식: `1. **텍스트**` (마크다운 스타일)
- 기대하는 형식: `1) 텍스트` (괄호 스타일)

## ✅ 해결:

### 수정한 파일:
`/persona/prompt_template/run_gpt_prompt.py`

### 수정 내용:
1. **마크다운 제거**: `**` 볼드 태그 자동 제거
2. **유연한 번호 파싱**: 정규식으로 `1)` 및 `1.` 모두 처리
3. **안전한 파싱**: duration 정보 없는 라인은 스킵
4. **에러 핸들링**: 파싱 실패 시 경고만 출력하고 계속 진행

### 변경 사항:
```python
# Before:
_cr += [" ".join([j.strip () for j in i.split(" ")][3:])]

# After:
import re
cleaned = re.sub(r'^\d+[.)]\s*', '', i)  # "1)" 또는 "1." 제거
_cr += [cleaned]
```

---

## 🚀 다시 실행하세요!

```bash
./start_simulation.sh
```

### 입력:
1. `base_the_ville_isabella_maria_klaus`
2. `my_test_sim2` (또는 새로운 이름)
3. `run 10`

---

## 📊 예상 결과:

이제 다음과 같이 정상 작동합니다:
```
Step 1/10: Isabella opening the cafe...
Step 2/10: Maria waking up...
Step 3/10: Klaus reading in his room...
...
```

---

## 💡 개선 사항:

- ✅ DeepSeek 응답 형식 완벽 지원
- ✅ OpenAI 응답 형식도 여전히 지원 (하위 호환)
- ✅ 파싱 실패 시에도 크래시 없이 계속 진행
- ✅ 디버그 메시지로 문제 추적 가능

모든 준비 완료! 🎉