# 🔧 빠른 해결책

## 문제: `FileExistsError`
이미 같은 이름의 시뮬레이션이 존재합니다.

## 즉시 해결 방법

### 옵션 1: 스마트 스크립트 사용 (추천) ✨
```bash
./smart_start.sh
```
- 자동으로 고유한 이름 생성
- 간단한 선택 메뉴 제공

### 옵션 2: 기존 스크립트 + 다른 이름
```bash
./start_simulation.sh
```
그리고 입력:
- 첫 번째: `base_the_ville_isabella_maria_klaus`
- 두 번째: **다른 이름 사용** (예시):
  - `my_sim_1`
  - `test_nov21`
  - `demo_1`
  - `sim_001`

### 옵션 3: 기존 폴더 모두 정리 후 시작
```bash
# 모든 테스트 시뮬레이션 삭제
rm -rf environment/frontend_server/storage/test*
rm -rf environment/frontend_server/storage/my_*
rm -rf environment/frontend_server/storage/sim_*

# 다시 시작
./start_simulation.sh
```

## 💡 팁
- 각 실행마다 다른 이름을 사용하세요
- 또는 `smart_start.sh`를 사용하면 자동으로 고유 이름 생성

## 📝 예시 입력
```
Enter the name of the forked simulation: base_the_ville_isabella_maria_klaus
Enter the name of the new simulation: demo_nov21  # ← 고유한 이름 사용!
Enter option: run 10
```