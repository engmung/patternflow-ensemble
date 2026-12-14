# Patternflow Ensemble

**[앙상블 열기](https://engmung.github.io/patternflow-ensemble/)** · [English](README.md) · [공연 준비 안내](https://engmung.github.io/patternflow-ensemble/show-guide.html#ko) · [하드웨어 설정](docs/hardware.md) · [오프라인 ZIP](https://github.com/engmung/patternflow-ensemble/releases/latest/download/Ensemble-Portable.zip)

앙상블은 여러 대의 [패턴플로우](https://github.com/engmung/Patternflow) LED 패널을 연결하고 MIDI 신호를 주고받는 브라우저 앱입니다. 노브를 돌려 화면과 음악을 함께 바꿀 수도 있어요. 아래 네 세트는 노트북만 있으면 바로 연주할 수 있습니다.

## 첫 연주

1. PC용 Chrome이나 Edge에서 [Christmas Eve](https://engmung.github.io/patternflow-ensemble/#christmas)를 여세요. **Demo**와 **Local only**는 그대로 두세요.
2. 음량을 낮추고 **Play**를 누른 뒤 **K4 · Spark**를 위로 드래그하세요. 트리의 불빛이 반짝이고 음악에 썰매 방울 소리가 더해집니다. 노브를 더블클릭하면 처음 값으로 돌아갑니다.
3. 재생 중에 **2**를 누르면 화면과 음악이 서서히 Saturn Eclipse로 바뀝니다. 다른 숫자 키도 눌러 보세요. **X**를 누르면 멈춥니다.

| 미리보기 | 키 | 세트 | 이렇게 해 보세요 |
| --- | :---: | --- | --- |
| [<img src="app/public/art/winter.webp" width="152" alt="크리스마스트리">](https://engmung.github.io/patternflow-ensemble/#christmas) | **1** | [Christmas Eve](https://engmung.github.io/patternflow-ensemble/#christmas) | **K2**를 올리면 나뭇가지가 나선형으로 펼쳐지고 피아노의 잔향이 길어집니다. |
| [<img src="app/public/art/saturn.webp" width="152" alt="토성과 고리">](https://engmung.github.io/patternflow-ensemble/#saturn) | **2** | [Saturn Eclipse](https://engmung.github.io/patternflow-ensemble/#saturn) | **K1**을 돌려 토성 고리의 기울기를 바꾸고 현악기 소리를 키워 보세요. |
| [<img src="app/public/art/neon.webp" width="152" alt="네온 불빛이 비치는 밤거리">](https://engmung.github.io/patternflow-ensemble/#neon) | **3** | [Neon Shift](https://engmung.github.io/patternflow-ensemble/#neon) | **K3**를 올리면 차가 많아지고 드럼 리듬이 촘촘해집니다. |
| [<img src="app/public/art/origin.webp" width="152" alt="격자로 반복되는 패턴">](https://engmung.github.io/patternflow-ensemble/#origin) | **0** | [Origin](https://engmung.github.io/patternflow-ensemble/#origin) | 음악이 서서히 사라집니다. **K2**를 끝까지 내리면 패턴도 멈춥니다. |

## 큰 화면에 띄우기

TV나 프로젝터를 연결하고 디스플레이를 확장하세요. **Perform**에서 **Screen ↗**을 누르고 팝업을 허용하세요. 새 창을 큰 화면으로 옮긴 뒤 그 창에서 **F**를 누르면 전체 화면이 됩니다. 노트북에서는 그대로 노브를 조작할 수 있어요.

[서울디자인창업센터 네트워크 파티에서 패널 한 대로 대형 화면과 음악을 조작한 모습을 보세요.](https://patternflow.work/inside/seunghun-sdsc-seoul)

**오프라인에서 쓸 때** · [휴대용 ZIP](https://github.com/engmung/patternflow-ensemble/releases/latest/download/Ensemble-Portable.zip)의 압축을 모두 풀고 `Ensemble/Open Ensemble.html`을 여세요. 네 세트가 모두 들어 있습니다. 다른 컴퓨터로 옮길 때는 폴더째 복사하세요.

## 패널과 MIDI 연결하기

실물 노브를 쓰려면 패턴플로우 패널과 허브로 쓸 ESP32-S3-DevKitC-1 보드가 필요합니다. [하드웨어 설정 안내](docs/hardware.md)에 따라 패널과 허브에 각각 맞는 앙상블 펌웨어를 설치하세요. 허브는 컴퓨터와 USB로, 패널과는 Wi-Fi로 연결됩니다.

- **Panels → USB**에서 허브를 연결하고 노브를 돌려 Perform 화면이 반응하는지 확인하세요. 하단에 **Local only**가 보이면 눌러서 패널을 선택하세요.
- **Panels → Map**에서 패널을 배치하고 서로 연결하세요. **K4 → Fourth knob**를 고르면 네 번째 노브로 Spark를 조절하고, **Steps patterns**를 고르면 패턴을 넘길 수 있습니다.
- **Nodes → Hub graph**에서 기기끼리 주고받을 MIDI 신호를 설정합니다. **Nodes → Connections**에서는 노브와 MIDI 신호를 현재 프로젝트에 연결합니다.

세트를 바꿀 때 패널의 패턴도 함께 바꾸려면 **Perform → Panel sync**에서 패널을 선택하고 **Read patterns**를 누르세요. 세트별로 연결할 패턴을 확인한 뒤 **Link panel**을 누르세요.

[패널용 ZIP](https://engmung.github.io/patternflow-ensemble/Ensemble-Panel-Trio.zip)에는 노브가 오른쪽에 있는 64 × 128 세로형 패널용 패턴 세 개가 들어 있습니다. Origin은 기본 내장 패턴입니다. **설치하면 선택한 패널의 사용자 패턴이 교체되므로 기존 패턴을 먼저 백업하세요.**

## 내 버전으로 만들어 공유하기

Perform에서 **Remix**로 사본을 만든 뒤 **Create**에서 화면이나 음악을 편집하세요. **Save**는 현재 브라우저에만 저장합니다. 다른 사람에게 보내려면 **Share → Export .pfensemble**로 파일을 내보내세요. 받은 사람은 **Home → Open file**에서 열 수 있습니다.

[개발 안내](app/README.md) · [라이선스와 크레딧](LICENSE.md)

[이승훈(@engmung)](https://github.com/engmung)과 앙상블 기여자들이 만들었습니다. 별도 표기가 없는 한 코드는 MIT, 직접 제작한 미디어와 문서는 CC BY-SA 4.0을 따릅니다. 리믹스에도 원작자 표기를 남겨 주세요.
