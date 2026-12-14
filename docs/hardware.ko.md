# 허브 한 대에 패턴플로우 여러 대 연결하기

[English](hardware.md) · [앙상블 소개](../README.ko.md) · [서울디자인페스티벌 예제](../examples/seoul-design-festival/README.ko.md)

패널 두 대로 시작하면 한쪽 노브를 돌릴 때 다른 쪽이 따라오는지 바로 확인할 수 있습니다. **ESP32-S3-DevKitC-1 보드 한 대**가 전체 패널의 허브 역할을 합니다. 컴퓨터는 허브에 USB로 연결하고 평소 쓰던 Wi-Fi를 그대로 사용하세요. 패널은 각각 전원을 켜고 허브의 Wi-Fi에 연결합니다.

- 실물이 없어도 [패널 8대 데모](../README.ko.md#장비-없이-패널-8대-조작해-보기)를 해 볼 수 있습니다.
- 이미 연결했다면 [노브와 장면 확인](#노브와-장면-확인)부터 시작하세요. 한 대로 화면과 음악을 조작하려면 [PC 화면 연결](#pc-화면-연결)로 이동하세요.

## 허브 준비

데이터 전송이 되는 USB 케이블, PC용 Chrome 또는 Edge, Git, Python 3, [PlatformIO](https://platformio.org/), Bash를 준비하세요. Windows에서는 Git Bash를 쓰면 됩니다. [앙상블 소스](https://github.com/engmung/patternflow-ensemble)를 내려받고 아래 명령 묶음은 각각 저장소 최상위 폴더에서 시작하세요.

1. 처음 펌웨어를 설치할 때는 허브 보드의 **COM** 단자에 연결합니다. [ensemble/hub](../ensemble/hub/)의 `hub_secrets.example.h`를 `hub_secrets.h`로 복사하고 복사본에 허브의 Wi-Fi 이름과 비밀번호를 입력하세요. 복사본은 공유하지 마세요.
2. 아래 `COMx` 대신 보드가 연결된 포트 이름을 넣으세요.

   ```bash
   cd ensemble/hub
   python -m platformio run -e hub
   python -m platformio run -e hub -t upload --upload-port COMx
   ```

3. 설치가 끝나면 케이블을 보드의 **USB** 단자로 옮깁니다. 이후 앙상블 연결과 MIDI, 펌웨어 업데이트에 이 단자를 씁니다. 허브의 Wi-Fi가 켜질 때까지 약 12초 기다리세요.

## 패널용 펌웨어 만들기

패널에 호환되는 앙상블 펌웨어가 이미 있으면 이 단계를 건너뛰세요. 기존 패널의 펌웨어와 사용자 패턴 원본을 먼저 보관하세요. 휴대용 앱 ZIP과 공연용 패턴 ZIP에는 펌웨어 설치 기능이 없습니다.

[설치 스크립트](../ensemble/panel/install.py)가 패턴플로우 소스에 앙상블 기능과 빌드 설정을 추가하고 쇼 플레이어 설정 두 곳을 바꾸므로 새 사본에서 진행합니다.

```bash
git clone https://github.com/engmung/Patternflow.git ../patternflow-panel
python ensemble/panel/install.py ../patternflow-panel
cd ../patternflow-panel
PF_BUILD_DIR="$HOME/pf-build" ./firmware/bundles/build.sh ensemble
```

버전이 맞지 않는다는 메시지가 나오면 설치를 멈추고 소스 버전을 확인하세요. 다음 단계에는 위에서 만든 **패널용** `$HOME/pf-build/firmware/firmware.bin`을 사용합니다.

## 패널 추가

패널을 추가하는 동안 허브의 Wi-Fi가 잠시 끊길 수 있으니 전시를 시작하기 전에 해 두세요. 업데이트 중에는 허브와 패널의 전원을 유지하세요.

1. 허브를 사용 중인 다른 콘솔이나 시리얼 모니터를 닫으세요. [앙상블](https://engmung.github.io/patternflow-ensemble/)에서 **Panels → USB**를 누르고 **Patternflow Ensemble**을 선택합니다. **Demo**에 보이는 기기들은 가상 패널입니다.
2. **Settings → Device setup → Firmware**에서 파일을 확인하세요. 브라우저가 이전 파일을 기억했다가 버전이 다르면 자동으로 보낼 수 있습니다. 기본 펌웨어를 쓰던 패널의 경우 **Choose firmware.bin**에서 위에서 만든 패널용 파일을 선택하세요.
3. 패널의 전원을 켜고 지금 연결된 네트워크에 맞춰 진행하세요.

   | 패널 상태 | 추가 방법 |
   | --- | --- |
   | 자체 `patternflow-…` Wi-Fi가 보임 | 약 30초 뒤 **Look for new panels**를 누르세요. 본인 패널 한 대만 선택한 뒤 **Bring 1 panel in**을 누릅니다. |
   | 이미 다른 Wi-Fi에 연결돼 있음 | 컴퓨터를 같은 Wi-Fi에 연결하세요. **Panels on this computer's Wi-Fi**에서 패널 이름이나 주소를 추가하고 해당 패널을 선택한 뒤 **Send 1 panel to the hub**를 누릅니다. |

4. **Panels**에 새 패널이 온라인으로 표시될 때까지 기다리세요. **Settings → Device setup → Panel settings**에서 **Identify**로 실제 장치를 확인한 뒤 민감도를 조정할 수 있습니다. 나머지 패널도 같은 순서로 추가하세요.

패널이 업데이트를 거부하면 패널의 K2를 길게 눌러 **NETWORK**를 열고 K4를 **UPDATE**로 돌린 뒤 다시 시도하세요.

## 노브와 장면 확인

1. **Panels → Map**에서 첫 패널의 K1을 돌려 해당 타일의 맨 위 막대가 움직이는지 확인하세요. 실제 설치한 위치에 맞게 타일을 드래그하세요.
2. **Only along wires → Off**를 고르고 **When a knob turns**에서 **Solo**로 설정하면 조작한 패널만 바뀝니다. **Sync**로 바꿔 다시 돌리면 연결된 패널들이 함께 따라옵니다. 마우스로 슬라이더를 움직일 때는 **By the rules**를 먼저 누르세요.
3. **Ripple**로 바꿔 한쪽 끝에서 돌리면 가까운 패널부터 따라옵니다. 지도에서 거리를 바꾸거나 **Knob by knob · Speed · Glide**의 **Speed**를 조절해 보세요. K4로 패턴을 넘기려면 **Steps patterns**, 네 번째 노브로 사용하려면 **Fourth knob**를 고르세요.
4. **This panel**에서 패널별로 패턴과 노브 값을 정하세요. **Scenes → Edit**에서 빈 줄의 **Save**를 누르고 **Done**을 선택하세요. 노브를 움직였다가 방금 만든 장면을 눌러 저장한 값으로 돌아오는지 확인하세요.

패널 8대를 설치할 때는 허브의 핫스팟을 패널 전용으로 쓰고 컴퓨터는 USB로 연결하세요. 핫스팟에 접속하는 컴퓨터와 휴대전화도 한 대씩 계산해 총 8대 이내를 권장합니다. 더 큰 구성에는 [공유기 모드](../ensemble/hub/hub_secrets.example.h)를 사용해 허브와 패널을 같은 전용 2.4 GHz 공유기에 연결하고 현장에서 모두 확인하세요.

허브는 패널 번호와 위치, 규칙, 연결선, 저장한 장면을 기억합니다. 다시 켜면 현재 값은 패널에서 읽으므로 시작할 때 원하는 장면을 한 번 불러오세요. 허브와 패널에 전원이 공급되는 동안 브라우저를 닫아도 패널끼리 연동됩니다.

## PC 화면 연결

1. **Home → Origin**을 열면 소리 없이 시작할 수 있습니다. **Perform**에서 **Internal**을 선택하고 **Start show**를 누르세요. 이미 재생 중이면 **Connect show**를 누릅니다. 화면 창이 열리도록 허용하세요.
2. **Panel #1 → Screen #2**처럼 입력 패널과 화면이 함께 보이는지 확인하세요. 번호는 다를 수 있습니다. **Local only**로 표시되면 눌러서 실물 패널을 고른 뒤 노브를 돌려 보세요.
3. **Panels → Map → K4**에서 **Fourth knob**를 선택하세요. **Perform**에서 음량을 낮추고 **1**을 누릅니다. K4를 돌리면 트리 불빛과 방울 소리가 함께 바뀝니다. **X**로 멈추세요.

화면과 음악을 조작할 때는 컴퓨터를 켜 두세요. 패널의 그림까지 같이 전환하려면 **Perform → Panel sync → Pattern targets**에서 패널을 선택하고 **Read patterns**를 누릅니다. 네 가지 연결을 확인하고 **Link panel**을 누르세요. 노브 조작만 할 때는 패턴을 추가로 설치할 필요가 없습니다. **패턴 세트를 설치하면 선택한 패널의 사용자 패턴이 교체됩니다.** 먼저 백업하고 [공연 준비 안내](https://engmung.github.io/patternflow-ensemble/show-guide.html#ko)를 따라 주세요.
