# Patternflow Ensemble

[English](README.md) · **[앙상블 열기](https://engmung.github.io/patternflow-ensemble/)** · [크리스마스 바로 연주하기](https://engmung.github.io/patternflow-ensemble/#christmas) · [패널 연결하기](docs/hardware.ko.md) · [오프라인 ZIP](https://github.com/engmung/patternflow-ensemble/releases/latest/download/Ensemble-Portable.zip)

**패턴플로우 앙상블은 여러 대의 [패턴플로우](https://github.com/engmung/Patternflow)를 허브 하나에 연결해 함께 조작하는 도구입니다.** 한 대의 노브를 돌렸을 때 어느 패널이 어떻게 따라올지 정할 수 있어요. 모두 동시에 바뀌게 하거나, 가까운 패널부터 물결처럼 퍼지게 하거나, 각자 따로 움직이게 할 수 있습니다. 마음에 드는 패턴과 노브 조합은 장면으로 저장해 뒀다가 버튼 하나나 MIDI 신호로 다시 불러옵니다.

## 서울디자인페스티벌에서 패널 8대를 함께 쓴 방법

[<img src="examples/seoul-design-festival/wall.jpg" width="52%" alt="코엑스 부스 벽에 네 대씩 두 줄로 걸린 패턴플로우 여덟 대가 서로 다른 패턴을 보여 주는 모습">](https://patternflow.work/inside/seunghun-sdf-seoul) [<img src="examples/seoul-design-festival/controls.jpg" width="46%" alt="부스 안쪽에서 본 허브와 앙상블을 띄운 노트북, MiniLab 3, 벽에 걸린 패널들">](examples/seoul-design-festival/README.ko.md)

앙상블은 2026년 11월 코엑스에서 열린 서울디자인페스티벌을 준비하면서 만들었습니다. 관람객은 마음에 드는 패널 앞에서 직접 노브를 돌려 봤어요. 다른 패턴을 소개할 때는 부스 안에서 MiniLab 3의 패드 하나를 누르면 Ableton Live를 거쳐 여덟 대가 한꺼번에 다음 장면으로 넘어갔습니다. 사진을 찍을 때는 슬라이더로 전체 밝기를 높이고, 평소에는 낮춰서 배터리를 아꼈어요.

[현장 영상](https://www.instagram.com/p/DgTXBUSSGrv/) · [빌드맵에서 사진 보기](https://patternflow.work/inside/seunghun-sdf-seoul) · [당시 연결 방법과 Live 세트, 날짜별 패턴 덱](examples/seoul-design-festival/README.ko.md) · [가상 패널 8대로 해 보기](#장비-없이-패널-8대-조작해-보기)

## 크리스마스 파티에서 패널 한 대로 화면과 음악 조작하기

[<img src="docs/images/christmas-eve-seoul.jpg" width="30%" alt="노브를 돌리는 손과 패널, 뒤쪽 대형 화면에 같은 트리가 보이는 파티 현장 영상 보기">](https://www.instagram.com/p/Dg68BQmyeos/) [<img src="app/public/art/winter.webp" width="67%" alt="앙상블에서 Christmas Eve를 열어 트리와 음악을 직접 조작해 보기">](https://engmung.github.io/patternflow-ensemble/#christmas)

[서울디자인창업센터 네트워크 파티](https://patternflow.work/inside/seunghun-sdsc-seoul)에서는 노트북에 앙상블을 띄우고 테이블 위에 패턴플로우 한 대를 놓았어요. 패널의 노브 네 개를 돌리면 대형 LED 화면의 트리와 행사장 음악이 함께 바뀌었습니다.

**[브라우저에서 Christmas Eve 연주하기](https://engmung.github.io/patternflow-ensemble/#christmas)** · [파티 현장 영상](https://www.instagram.com/p/Dg68BQmyeos/) · [패널과 대형 화면 연결하기](https://engmung.github.io/patternflow-ensemble/show-guide.html#ko)

패널이 없어도 마우스로 해 볼 수 있어요. **Demo**와 **Local only**는 그대로 두고 음량을 낮춘 뒤 화면 아래의 **Play**를 누르세요.

- **K4 · Spark**를 위로 드래그하면 트리의 불빛이 반짝이고 썰매 방울 소리가 더해집니다.
- **K2 · Bloom**을 올리면 나뭇가지가 나선형으로 펼쳐지고 피아노의 잔향이 길어집니다.
- **2**를 누르면 화면과 음악이 서서히 Saturn Eclipse로 바뀝니다. 트리로 돌아오려면 **1**, 멈추려면 **X**를 누르세요.

<details>
<summary>네 가지 세트 미리보기와 화면 연결, 리믹스 방법</summary>

| 미리보기 | 키 | 세트 | 이렇게 해 보세요 |
| --- | :---: | --- | --- |
| [<img src="app/public/art/winter.webp" width="152" alt="크리스마스트리">](https://engmung.github.io/patternflow-ensemble/#christmas) | **1** | [Christmas Eve](https://engmung.github.io/patternflow-ensemble/#christmas) | 연주 중에 노브를 더블클릭하면 처음 값으로 돌아갑니다. |
| [<img src="app/public/art/saturn.webp" width="152" alt="토성과 고리">](https://engmung.github.io/patternflow-ensemble/#saturn) | **2** | [Saturn Eclipse](https://engmung.github.io/patternflow-ensemble/#saturn) | **K1**을 돌려 토성 고리의 기울기를 바꾸고 현악기 소리를 키워 보세요. |
| [<img src="app/public/art/neon.webp" width="152" alt="네온 불빛이 비치는 밤거리">](https://engmung.github.io/patternflow-ensemble/#neon) | **3** | [Neon Shift](https://engmung.github.io/patternflow-ensemble/#neon) | **K3**를 올리면 차가 많아지고 드럼 리듬이 촘촘해집니다. |
| [<img src="app/public/art/origin.webp" width="152" alt="격자로 반복되는 패턴">](https://engmung.github.io/patternflow-ensemble/#origin) | **0** | [Origin](https://engmung.github.io/patternflow-ensemble/#origin) | 음악이 서서히 사라집니다. **K2**를 끝까지 내리면 패턴도 멈춥니다. |

디스플레이를 확장한 뒤 **Perform → Screen ↗**을 누르세요. 새 창을 대형 화면으로 옮기고 그 창에서 **F**를 누르면 전체 화면이 됩니다. 실물 노브를 쓰려면 **Local only**를 눌러 패널을 선택하세요. 지도에서 **K4 → Fourth knob**를 고르면 Spark를 조절하고, **Steps patterns**를 고르면 패턴을 넘깁니다.

세트와 함께 패널의 그림도 바꾸려면 **Perform → Panel sync**에서 패널을 선택하고 **Read patterns**를 누르세요. 연결할 패턴을 확인한 뒤 **Link panel**을 누릅니다. [패널용 ZIP](https://engmung.github.io/patternflow-ensemble/Ensemble-Panel-Trio.zip)에는 노브가 오른쪽에 있는 64 × 128 세로형 패널용 패턴 세 개가 들어 있습니다. Origin은 기본 내장 패턴입니다. **설치하면 선택한 패널의 사용자 패턴이 교체되므로 먼저 백업하세요.**

Perform에서 **Remix**로 사본을 만들고 **Create**에서 편집한 뒤 **Share → Export .pfensemble**로 내보내세요. 다른 컴퓨터에서는 **Home → Open file**로 열 수 있어요. **Save**는 현재 브라우저에만 저장합니다.

</details>

## 장비 없이 패널 8대 조작해 보기

브라우저에서 가상 패널을 사진처럼 배치해 보세요. 지도에는 패널마다 패턴 번호와 노브 값 네 개가 표시됩니다. **맨 위 막대**가 첫 번째 노브(K1)의 값입니다.

1. PC용 Chrome이나 Edge에서 [앙상블](https://engmung.github.io/patternflow-ensemble/)을 열고 **Panels → Map**으로 이동한 뒤 **Demo**를 선택하세요.
2. **Demo** 영역의 **Panels** 슬라이더를 10에서 **8**로 옮기세요. 지도 위에서 **2D → Arrange … → Grid**를 고르면 네 대씩 두 줄로 놓입니다.
3. **When a knob turns**에서 **Ripple**을 고르세요. **Only along wires**는 **Off**로 둡니다.
4. 지도에서 **1번** 패널을 클릭하세요. **Set from the console**에서 **This panel**을 **By the rules**로 바꾼 뒤 **K1**을 오른쪽 끝까지 밀어 보세요. 가까운 패널부터 맨 위 막대가 차오릅니다. **8번** 패널을 클릭하고 K1을 반대로 밀면 이번엔 반대쪽에서 시작해요.

**Sync**를 고르면 여덟 대가 한꺼번에 움직이고, **Solo**를 고르면 선택한 한 대만 바뀝니다. **Knob by knob · Speed · Glide**를 열면 네 개의 노브와 패턴 전환에 각각 다른 규칙을 줄 수 있어요. 창이 좁으면 지도 아래에 접힌 규칙을 펼쳐 보세요.

윗줄과 아랫줄을 따로 움직이려면 **Wire**를 켜고 같은 줄에서 이웃한 패널끼리 드래그해 이으세요. 두 줄을 다 이었으면 **Wire**를 끄고 **Only along wires → On**을 고르세요. 이제 **Sync**로 K1을 움직이면 같은 줄 네 대만 따라옵니다.

## 실제 패널로 구성하기

패널마다 전원을 연결하면 각자 저장된 패턴을 그립니다. 여러 대를 묶는 데 필요한 허브는 **ESP32-S3-DevKitC-1 한 대**입니다. 허브는 패널들과 Wi-Fi로, 컴퓨터와 USB로 연결됩니다. 브라우저를 닫아도 허브가 켜져 있으면 패널끼리 정해 둔 규칙대로 움직입니다.

| 하고 싶은 일 | 설정 방법 |
| --- | --- |
| 패널 두 대부터 연결하기 | [허브와 패널에 펌웨어를 설치](docs/hardware.ko.md)하고 **Panels → USB**에서 허브를 연결하세요. 패널을 한 대씩 추가하고 지도에서 실제 위치에 맞춰 놓으세요. |
| 패널마다 다른 패턴 띄우기 | 한 대씩 선택해 **This panel**에서 **Pattern**을 바꾸세요. **Scenes → Edit**에서 빈칸의 **Save**를 누르면 이 조합을 저장할 수 있어요. 허브 한 대에 장면 여덟 개까지 저장됩니다. |
| 같은 패턴으로 함께 넘기기 | 패턴 전환 규칙을 **Sync**로 설정하세요. 패턴 번호가 전달되므로 같은 그림을 띄우려면 각 패널의 패턴 순서도 같아야 합니다. |
| MIDI 컨트롤러 연결하기 | **Nodes → Hub graph**에서 패널에 보낼 신호를 정하고 **MIDI monitor**에서 확인하세요. 컴퓨터에서 연 프로젝트에 노브나 MIDI를 연결할 때는 **Nodes → Connections**를 씁니다. |

예를 들어 1번 패널의 K1을 돌리면 허브가 MIDI 채널 1로 CC 24를 보냅니다. **Nodes**가 꺼져 있으면 음악 프로그램에서 채널 1로 CC 20을 보내 이 노브의 값을 정할 수 있어요. **Nodes**를 켜면 들어오는 CC 신호는 직접 연결한 노드를 따라갑니다. 어느 쪽이든 채널 16으로 36~43번 노트를 보내면 1~8번 장면을 불러올 수 있습니다. [MIDI 신호표 보기](ensemble/PROTOCOL.md#midi-the-hubs-usb-jack)

[공연 준비 안내](https://engmung.github.io/patternflow-ensemble/show-guide.html#ko) · [펌웨어와 통신 규격](ensemble/) · [앱 개발 안내](app/README.md) · [라이선스와 크레딧](LICENSE.md)

오프라인에서는 [휴대용 ZIP](https://github.com/engmung/patternflow-ensemble/releases/latest/download/Ensemble-Portable.zip)의 압축을 모두 풀고 `Ensemble/Open Ensemble.html`을 여세요. 다른 컴퓨터로 옮길 때는 폴더째 복사하세요.

[이승훈(@engmung)](https://github.com/engmung)과 앙상블 기여자들이 만들었습니다. 별도 표기가 없는 한 코드는 MIT, 문서와 전시 사진을 포함한 직접 제작 미디어는 CC BY-SA 4.0을 따릅니다.
