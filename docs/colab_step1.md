# Google Colab으로 Step 1 하기 ☁️

PC에 아무것도 설치하기 싫거나, GPU가 없다면 **Google Colab**이 가장 쉽습니다.
[colab.research.google.com](https://colab.research.google.com) 에서 새 노트북을 만들고,
아래 셀들을 순서대로 복사해 실행하세요.

> 💡 상단 메뉴 **런타임 → 런타임 유형 변경 → 하드웨어 가속기: GPU(T4)** 로 바꾸면
> 시뮬레이션이 훨씬 빨라집니다. (무료 T4 GPU)

---

### 셀 1 — 설치

```python
!pip install lerobot rerun-sdk -q
print("설치 완료 ✅")
```

### 셀 2 — 설치/GPU 확인

```python
import torch, lerobot
print("lerobot:", lerobot.__version__)
print("GPU 사용 가능:", torch.cuda.is_available())
```

### 셀 3 — 데이터셋 메타데이터 탐색

```python
from lerobot.datasets.lerobot_dataset import LeRobotDatasetMetadata

meta = LeRobotDatasetMetadata("lerobot/aloha_sim_transfer_cube_human")
print("로봇 타입 :", meta.robot_type)
print("에피소드  :", meta.total_episodes)
print("FPS       :", meta.fps)
print("카메라    :", list(meta.camera_keys))
print("\n특징 스키마:")
for k, v in meta.features.items():
    print(f"  {k:<28} {v.get('dtype')}  {v.get('shape')}")
```

### 셀 4 — 첫 프레임 로드해서 shape 보기

```python
from lerobot.datasets.lerobot_dataset import LeRobotDataset

ds = LeRobotDataset("lerobot/aloha_sim_transfer_cube_human", episodes=[0])
sample = ds[0]
for k, v in sample.items():
    print(f"  {k:<28} {tuple(v.shape) if hasattr(v,'shape') else v}")
```

### 셀 5 — Rerun 시각화 (노트북 안에 임베드)

```python
import rerun as rr
from lerobot.datasets.lerobot_dataset import LeRobotDataset

ds = LeRobotDataset("lerobot/aloha_sim_transfer_cube_human", episodes=[0])
rr.init("lerobot_colab")

for i in range(min(len(ds), 100)):   # 앞 100프레임만
    frame = ds[i]
    rr.set_time_sequence("frame", i)
    for key, value in frame.items():
        if key.startswith("observation.images"):
            img = (value.permute(1, 2, 0).numpy() * 255).astype("uint8")
            rr.log(key, rr.Image(img))

rr.notebook_show()   # Colab 셀 안에 뷰어가 뜹니다
```

### 셀 6 — 시뮬레이터에서 사전학습 정책 평가

```python
!pip install gym-aloha -q
!lerobot-eval \
  --policy.path=lerobot/act_aloha_sim_transfer_cube_human \
  --env.type=aloha \
  --env.task=AlohaTransferCube-v0 \
  --eval.n_episodes=2 \
  --output_dir=outputs/eval
```

### 셀 7 — 결과 영상 보기

```python
from pathlib import Path
from IPython.display import Video

mp4s = sorted(Path("outputs/eval").rglob("*.mp4"))
print("생성된 영상:", mp4s)
if mp4s:
    display(Video(str(mp4s[0]), embed=True))
```

---

로봇이 스스로 큐브를 옮기는 영상이 나오면 Step 1 성공입니다! 🎉
흥미가 생겼다면 **Step 2 (SO-100 로봇팔 DIY)** 로 넘어가세요.
