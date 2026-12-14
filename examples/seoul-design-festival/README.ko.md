# 서울디자인페스티벌에서 패널 8대 조작하기

[English](README.md) · [앙상블 소개](../../README.ko.md) · [현장 사진](https://patternflow.work/inside/seunghun-sdf-seoul) · [11월 28일 영상](https://www.instagram.com/p/DgTXBUSSGrv/)

2026년 11월 26일부터 29일까지 서울 코엑스 부스 벽에 패턴플로우를 네 대씩 두 줄로 걸었습니다. 관람객은 앞에서 각자 노브를 돌리고, 설명하는 사람은 자리에서 여덟 대의 패턴을 한꺼번에 바꿀 수 있었어요.

![왼쪽 아래 허브, 앙상블을 띄운 노트북과 MiniLab 3, 위쪽 벽의 패턴플로우](controls.jpg)

사진 왼쪽 아래에 있는 작은 보드가 허브입니다. MiniLab 3에서 보낸 MIDI 신호는 노트북의 Ableton Live를 거쳐 USB로 허브에 들어갑니다. 허브는 Wi-Fi로 패널들에 바뀐 값을 보냅니다.

## 장면 두 개부터 만들어 보기

당시 쓴 [Live 세트](sdf.als)에는 장면을 부르는 MIDI 신호가 들어 있습니다. **실제 장면과 노드 설정은 당시 허브에 저장돼 있어 이 파일에 포함되지 않습니다.** 아래는 같은 방식으로 새 장면 두 개를 만드는 예입니다. 가상 패널로 연습할 때는 Live도 필요 없어요.

1. [앙상블](https://engmung.github.io/patternflow-ensemble/)의 **Panels → Map**에서 **Demo**를 고르세요. **Panels**를 **8**로 맞추고 **Arrange … → Grid**를 누릅니다. [실물 패널](../../docs/hardware.ko.md)을 쓴다면 **USB**로 연결하고, 패널마다 번호를 확인해 지도에서도 실제 위치에 맞춰 놓으세요.
2. **When a knob turns**에서 **Solo**를 선택하세요. 패널을 한 대씩 클릭하고 **This panel**에서 각자 다른 패턴과 노브 값을 정하세요.
3. **Scenes → Edit**에서 빈칸에 이름을 쓰고 그 줄의 **Save**를 누르세요. 여기서는 1번과 2번이 비어 있다고 가정합니다.
4. 패널 하나를 고르고 **Set from the console → All at once**를 누르세요. **Pattern**을 바꾸면 여덟 대가 같은 번호의 패턴으로 넘어갑니다. 이 조합을 두 번째 장면으로 저장하세요. **Done**을 누르고 두 장면 버튼을 번갈아 눌러 보세요.

이제 관람객이 각자 노브를 조작하는 동안에도 버튼 한 번으로 벽 전체의 패턴을 바꿀 수 있습니다. 장면마다 노드 연결까지 다르게 쓰려면 저장할 때 **Save the nodes too**를 켜세요. 모든 장면에서 같은 연결을 쓰려면 꺼 두세요.

## 전시 때 사용한 패턴 덱

| 날짜 | 커뮤니티 덱 | 패턴 수 |
| --- | --- | ---: |
| 11월 26일 | [1126.](https://community.patternflow.work/community/d/7cd074ee6daf48c9) | 19 |
| 11월 27일 | [sdf_1127](https://community.patternflow.work/community/d/c8f06759fa064811) | 20 |
| 11월 28일 | [sdf_1128](https://community.patternflow.work/community/d/a68d3039623949e4) | 20 |

실물 패널에 쓰려면 덱 하나의 주소를 복사해 **Create → Patterns**에 붙여 넣고 **Add**를 누르세요. 패턴 순서와 설치 대상을 확인하세요. **설치하면 선택한 모든 패널에서 기존 사용자 패턴이 교체되므로 먼저 백업하세요.** 장면에는 패턴 번호가 저장됩니다. 덱을 바꾼 뒤에는 장면마다 의도한 패턴이 나오는지 확인하세요.

전시 당시와 펌웨어 버전이 다르면 큰 패턴이 메모리에 들어가지 않을 수 있습니다. 설치 중에 `Still not enough memory after a restart`가 뜨면 가장 큰 패턴을 빼고 다시 시도하세요. [전시 당시와 이후 버전의 메모리 비교](https://github.com/engmung/patternflow-exhibition-2026/tree/main/ensemble#limits-and-known-problems)

## Ableton Live로 장면 불러오기

[sdf.als](sdf.als)는 Live 12.4 Suite에서 저장한 세트로, Core Library와 Suite 기본 장치를 사용합니다. 허브의 **USB** 단자를 컴퓨터에 연결한 뒤 세트를 열고 아래 두 트랙의 **MIDI To**를 확인하세요.

| 트랙 | 출력 | 해 볼 일 |
| --- | --- | --- |
| **Scene** | Patternflow Ensemble, 채널 16 | 첫 두 클립을 번갈아 실행해 1번과 2번 장면을 부르세요. 한 마디짜리 클립 여덟 개가 36~43번 노트를 각각 하나씩 보냅니다. Loop는 꺼져 있습니다. |
| **2-MIDI** | Patternflow Ensemble, 채널 1 | **CC Control**의 조절기를 슬라이더에 매핑하세요. **Nodes → Hub graph**에서 **MIDI CC** 노드를 추가하고 **Learn**을 누른 뒤 슬라이더를 움직이세요. 출력을 **Panel Output → Brightness**에 연결하고 대상 패널을 확인한 뒤 **Nodes**를 켜세요. |

다른 음악 프로그램에서도 같은 [MIDI 신호](../../ensemble/PROTOCOL.md#midi-the-hubs-usb-jack)를 보내면 됩니다. 전체 밝기만 조절할 때는 **Nodes**를 끄고 허브에 **채널 16, CC 28**을 보내 보세요. 작은 값부터 올리면 됩니다.

## 출처

사진과 Live 세트는 [이승훈](https://github.com/engmung)이 만들었고 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)을 따릅니다. [패널 벽 사진](wall.jpg)은 [빌드맵](https://patternflow.work/inside/seunghun-sdf-seoul)에서, 조작석 사진과 Live 파일은 [전시 기록](https://github.com/engmung/patternflow-exhibition-2026/tree/main/ensemble)에서 원본 그대로 가져왔습니다. 개별 패턴의 작가와 라이선스는 커뮤니티의 각 작품 페이지에서 확인하세요.
