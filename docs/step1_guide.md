# Step 1 상세 실습 가이드 🟢

실물 로봇 없이, 파이썬만으로 피지컬 AI를 맛보는 단계입니다.
아래를 순서대로 따라 하면 됩니다. (예상 소요: 30분 ~ 1시간)

---

## 0. 준비물

- **Python 3.10 이상** (3.10 / 3.11 권장)
- 인터넷 연결 (데이터셋·모델을 Hugging Face Hub에서 내려받습니다)
- (선택) NVIDIA GPU — 시뮬레이션·학습을 훨씬 빠르게 해줍니다. 없어도 데이터 탐색/시각화는 문제없습니다.

> Windows 사용자는 [Anaconda/Miniconda](https://docs.conda.io/en/latest/miniconda.html) 사용을 권장합니다.

---

## 1. 설치

```bash
# 저장소 클론
git clone https://github.com/ufo602/Physical-AI.git
cd Physical-AI

# 가상환경
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 기본 설치
pip install --upgrade pip
pip install lerobot rerun-sdk
```

`ffmpeg`가 필요할 수 있습니다. 없다면:

```bash
# conda 사용 시
conda install -c conda-forge ffmpeg
# Ubuntu
sudo apt-get install -y ffmpeg
# macOS
brew install ffmpeg
```

**설치 확인:**

```bash
python scripts/01_check_install.py
```

`✅ lerobot`, `✅ torch`가 뜨면 성공입니다.

---

## 2. 공개 데이터셋 탐색

다른 사람이 미리 수집해 둔 로봇 데이터가 어떻게 생겼는지 봅니다.
전체를 받지 않고 **메타데이터**부터 확인하는 게 요령입니다.

```bash
python scripts/02_explore_dataset.py
```

출력에서 이런 것들을 확인하세요:

- `robot_type` — 어떤 로봇으로 수집했는가 (예: aloha)
- `total_episodes` / `total_frames` — 데이터 규모
- `fps` — 초당 프레임 수
- `features` 스키마 — **핵심!**
  - `observation.state` : 로봇 관절 각도 (센서 입력)
  - `observation.images.*` : 카메라 영상
  - `action` : 로봇이 취해야 할 다음 동작 (정답 라벨)

로봇은 결국 **"지금 관절 상태 + 카메라 영상"을 보고 → "다음 동작"을 예측**하도록 학습됩니다.
데이터셋이 바로 그 (입력 → 정답) 쌍의 모음이라는 걸 여기서 체감할 수 있습니다.

다른 데이터셋도 바꿔서 보세요:

```bash
python scripts/02_explore_dataset.py --repo-id lerobot/pusht
python scripts/02_explore_dataset.py --repo-id lerobot/aloha_mobile_cabinet --load-frame
```

---

## 3. 데이터셋 시각화 (Rerun)

수치만으론 와닿지 않으니, 실제 로봇 동작을 눈으로 봅니다.

**로컬 PC (뷰어 창이 뜸):**

```bash
python scripts/03_visualize_dataset.py
```

**헤드리스 서버 / Colab (파일로 저장 후 나중에 열기):**

```bash
python scripts/03_visualize_dataset.py --save episode.rrd
# 로컬에서:  pip install rerun-sdk && rerun episode.rrd
```

Rerun 창에서 타임라인을 드래그하면, 카메라 영상이 넘어가는 동안 관절 수치 그래프가
같이 움직이는 걸 볼 수 있습니다. "영상 ↔ 관절값 ↔ 동작"이 시간축으로 묶여 있다는 감이 옵니다.

---

## 4. 시뮬레이터에서 AI 정책 구동

이미 학습된 AI 모델(정책)을 가상 로봇팔에 올려, 스스로 물건을 집게 해봅니다.

**시뮬레이터 의존성 추가 설치:**

```bash
pip install gym-aloha          # ALOHA(큐브 옮기기) 환경
# 또는
pip install gym-pusht          # PushT(물체 밀기) 환경
```

**실행:**

```bash
python scripts/04_eval_sim.py --n-episodes 2
```

내부적으로 아래 CLI를 실행합니다:

```bash
lerobot-eval \
  --policy.path=lerobot/act_aloha_sim_transfer_cube_human \
  --env.type=aloha \
  --env.task=AlohaTransferCube-v0 \
  --eval.n_episodes=2 \
  --output_dir=outputs/eval
```

끝나면 `outputs/eval/` 폴더에 로봇이 움직이는 **mp4 영상**과 성공률(success rate)이 저장됩니다.
GPU가 없으면 몇 분 걸릴 수 있어요.

> 💡 `ACT`, `Diffusion Policy`, `SmolVLA`, `pi0` 등 다양한 사전학습 정책이
> [huggingface.co/lerobot](https://huggingface.co/lerobot) 에 공개돼 있습니다.
> `--policy-path` 만 바꿔서 다른 모델도 돌려보세요.

---

## 다음 단계

Step 1이 재밌었다면 → **Step 2 (SO-100/SO-101 로봇팔 조립)** 로 넘어가세요.
직접 팔을 움직여 데이터를 녹화하고(`lerobot-record`), 내 데이터로 모방학습을 돌려
로봇이 스스로 움직이게 만드는 단계입니다.

## 문제 해결 (Troubleshooting)

| 증상 | 해결 |
|------|------|
| `ffmpeg` 관련 에러 | 위 ffmpeg 설치 참고 |
| 데이터셋 다운로드가 느림 | 처음 한 번만 캐시(`~/.cache/huggingface`)에 받고 이후엔 빠름 |
| Rerun 창이 안 뜸 (서버) | `--save file.rrd` 로 저장 후 로컬에서 열기 |
| 시뮬레이션이 너무 느림 | GPU 사용 권장, 또는 `--n-episodes 1` 로 축소 |
| `gym-aloha not found` | `pip install gym-aloha` 별도 설치 |
