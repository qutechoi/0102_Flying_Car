# 디버그 가이드 - Flying Car Game

게임이 제대로 시작되지 않을 때 이 가이드를 따라주세요.

## 1단계: 게임 실행 및 초기 메시지 확인

게임을 실행하면 콘솔에 다음과 같은 메시지가 나타나야 합니다:

```
Initializing Flying Car Game...
✓ Sound system initialized
(또는 Warning: Sound system disabled - ...)

==================================================
GAME STARTED - Main loop running
==================================================

Controls:
  In Menu: Press 1/2/3 to select difficulty
  In Game: Press SPACE to jump
  Press ESC to return to menu
```

**만약 여기서 에러가 발생하면:**
- pygame이 제대로 설치되었는지 확인: `pip install pygame`
- Python 버전 확인: Python 3.7 이상 필요

## 2단계: 메뉴 화면 확인

게임 창이 열리면 다음이 보여야 합니다:
- 제목: "FLYING CAR GAME"
- 부제목: "Select Difficulty (Jump Control)"
- 힌트: "Press SPACE for Normal or 1/2/3 to choose"
- 3개의 난이도 옵션 (Easy/Normal/Hard)

**만약 화면이 안 보이면:**
- 게임 창이 다른 창 뒤에 숨어있는지 확인
- Alt+Tab으로 창 전환 시도
- 작업 표시줄에서 게임 창 찾기

## 3단계: 난이도 선택

### 방법 1: SPACE 키로 빠른 시작
콘솔에서 다음 메시지를 확인하세요:
```
SPACE in menu - selecting Normal difficulty
Game ready - in_menu: False, difficulty: Normal
```

### 방법 2: 숫자 키로 선택
- `1` 키: Easy
- `2` 키: Normal
- `3` 키: Hard

콘솔 메시지 예:
```
Normal difficulty selected
Game ready - in_menu: False, difficulty: Normal
```

**만약 키 입력이 안되면:**
- 게임 창이 활성화(포커스)되어 있는지 확인
- 게임 창을 클릭하여 포커스 설정
- 키보드 한/영 상태 확인

## 4단계: 게임 화면 전환 확인

난이도를 선택하면:
- 메뉴가 사라지고 게임 화면으로 전환
- 파란 하늘 배경이 보임
- 흰 구름이 움직임
- 빨간 스포츠카가 중앙에 있음
- "Press SPACE to start!" 메시지가 보임

콘솔에 다음과 같은 메시지가 1초마다 나타납니다:
```
[Frame 60] in_menu: False, game_started: False, pipes: 0, score: 0
[Frame 120] in_menu: False, game_started: False, pipes: 0, score: 0
```

**만약 메뉴에서 벗어나지 않으면:**
- 난이도 선택이 제대로 되었는지 콘솔 확인
- ESC 키를 눌러 초기화 후 다시 시도

## 5단계: 게임 시작

게임 화면에서 `SPACE` 키를 누르면:

콘솔 메시지:
```
SPACE pressed - game_started: False, game_over: False
Starting game!
```

그 후:
```
[Frame 180] in_menu: False, game_started: True, pipes: 1, score: 0
[Frame 240] in_menu: False, game_started: True, pipes: 2, score: 0
```

게임 화면:
- 차가 위로 점프
- 건물(파이프)이 오른쪽에서 나타나기 시작
- "Press SPACE to start!" 메시지가 사라짐

**만약 차가 움직이지 않으면:**
- 콘솔에서 "SPACE pressed" 메시지가 나타나는지 확인
- 게임 창이 활성화되어 있는지 확인
- SPACE 키를 여러 번 눌러보기

## 6단계: 플레이 확인

정상 작동 시:
- SPACE를 누를 때마다 차가 위로 점프
- 건물이 왼쪽으로 이동
- 건물을 통과하면 점수 증가
- 건물과 충돌하면 "GAME OVER!" 메시지

콘솔 메시지:
```
Car jump
Car jump
[Frame 300] in_menu: False, game_started: True, pipes: 3, score: 2
```

## 문제 해결 체크리스트

### 게임이 전혀 시작되지 않음
- [ ] pygame 설치 확인: `pip list | grep pygame`
- [ ] Python 버전 확인: `python --version` (3.7 이상)
- [ ] 콘솔에서 에러 메시지 확인

### 메뉴는 보이지만 난이도 선택이 안됨
- [ ] 게임 창 클릭하여 포커스 설정
- [ ] 키보드 언어 확인 (한/영)
- [ ] 콘솔에서 키 입력 메시지 확인

### 게임 화면은 나오지만 차가 안움직임
- [ ] SPACE 키를 눌렀는지 확인
- [ ] 콘솔에서 "SPACE pressed" 메시지 확인
- [ ] 게임 창이 활성화되어 있는지 확인

### 차는 움직이지만 건물이 안나옴
- [ ] 콘솔에서 pipes 개수 확인
- [ ] 1.5초 정도 기다려보기 (첫 건물 생성 시간)
- [ ] game_started가 True인지 콘솔에서 확인

### 프레임 메시지가 안나옴
- [ ] 게임이 실행 중인지 확인 (창이 응답하는지)
- [ ] 60프레임(1초) 정도 기다려보기
- [ ] 작업 관리자에서 프로세스 확인

## 디버그 출력 예시

### 정상 실행 시:
```
Initializing Flying Car Game...
✓ Sound system initialized

==================================================
GAME STARTED - Main loop running
==================================================

Controls:
  In Menu: Press 1/2/3 to select difficulty
  In Game: Press SPACE to jump
  Press ESC to return to menu

[Frame 60] in_menu: True, game_started: False, pipes: 0, score: 0

Normal difficulty selected
Game ready - in_menu: False, difficulty: Normal

[Frame 120] in_menu: False, game_started: False, pipes: 0, score: 0

SPACE pressed - game_started: False, game_over: False
Starting game!

[Frame 180] in_menu: False, game_started: True, pipes: 1, score: 0

Car jump
Car jump

[Frame 240] in_menu: False, game_started: True, pipes: 2, score: 1
```

## 추가 도움

위의 단계를 모두 시도했는데도 문제가 해결되지 않으면:

1. 콘솔의 전체 출력을 복사
2. 어느 단계에서 멈췄는지 기록
3. 에러 메시지가 있다면 함께 기록
4. 개발자에게 전달

## 간단한 테스트

게임 실행 후 다음 순서로 테스트:
1. 창이 열리는가? → YES/NO
2. 메뉴가 보이는가? → YES/NO
3. 키를 누르면 콘솔에 메시지가 나타나는가? → YES/NO
4. 게임 화면으로 전환되는가? → YES/NO
5. 차가 보이는가? → YES/NO
6. SPACE를 누르면 차가 움직이는가? → YES/NO
7. 건물이 나타나는가? → YES/NO

어느 단계에서 NO가 나오는지 확인하여 문제를 찾으세요!
