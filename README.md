# Physical AI 체험하기 🤖

로봇 없이 소프트웨어로 시작해서, 실제 저가형 오픈소스 로봇팔까지 — **피지컬 AI(Physical AI)를 단계별로 직접 경험**하기 위한 학습 저장소입니다.

Hugging Face의 [`lerobot`](https://github.com/huggingface/lerobot) 라이브러리를 중심으로 진행합니다.

---

## 🗺️ 3단계 로드맵

| 단계 | 내용 | 예산 | 상태 |
|------|------|------|------|
| 🟢 **Step 1** | 무료 소프트웨어 & 시뮬레이션 (Colab/PC) | 0원 | ✅ **여기서 시작** |
| 🟡 Step 2 | SO-100/SO-101 미니 로봇팔 조립 & 원격조종 데이터 수집 | 20~40만 원 | 예정 |
| 🔴 Step 3 | Jetson Orin Nano 엣지 추론 + 멀티카메라 풀스택 | 50~100만 원 | 예정 |

---

## 🟢 Step 1. 무료로 맛보기 (예산 0원)

실물 로봇 없이 파이썬 환경에서 `lerobot`을 설치하고, 남들이 미리 수집해 둔 **공개 데이터셋**과 **시뮬레이터**를 돌려보며 로봇 학습이 어떻게 이뤄지는지 감을 잡는 단계입니다.

### 이 저장소로 할 수 있는 것

1. **설치 검증** — `lerobot`이 제대로 깔렸는지 확인
2. **공개 데이터셋 탐색** — 로봇 관절 수치와 카메라 영상이 어떻게 묶여 있는지 확인
3. **데이터셋 시각화** — `Rerun.io` 뷰어로 실제 로봇 동작 데이터를 눈으로 보기
4. **시뮬레이터에서 AI 정책 구동** — 학습된 VLA/모방학습 모델(ACT, Diffusion Policy 등)을 가상 로봇팔에서 돌려보고 성공률 확인

### 📂 스크립트

| 파일 | 설명 | 필요 환경 |
|------|------|-----------|
| `scripts/01_check_install.py` | 설치 및 버전 확인 | CPU |
| `scripts/02_explore_dataset.py` | 공개 데이터셋 구조 탐색 (다운로드 없이 메타데이터부터) | CPU |
| `scripts/03_visualize_dataset.py` | Rerun 뷰어로 에피소드 시각화 | CPU |
| `scripts/04_eval_sim.py` | 시뮬레이터에서 사전학습 정책 평가 → mp4 저장 | GPU 권장 |

### 🚀 빠른 시작

```bash
# 1) 저장소 클론
git clone https://github.com/ufo602/Physical-AI.git
cd Physical-AI

# 2) 가상환경 + 설치 (Python 3.10 이상 권장)
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install lerobot

# (시뮬레이터까지 돌리려면 추가 설치 — docs/step1_guide.md 참고)

# 3) 설치 확인
python scripts/01_check_install.py

# 4) 데이터셋 탐색
python scripts/02_explore_dataset.py
```

### ☁️ Colab에서 클릭 한 번으로 시작 (설치 필요 없음, 추천)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ufo602/Physical-AI/blob/claude/lerobot-step1-simulation-32viar/notebooks/step1_colab.ipynb)

위 배지를 누르면 [`notebooks/step1_colab.ipynb`](notebooks/step1_colab.ipynb) 가 Colab에서 바로 열립니다.
런타임 유형을 **T4 GPU**로 바꾼 뒤 셀을 위에서부터 실행하면, 마지막에 **가상 로봇팔이 스스로 큐브를 옮기는 영상**이 나옵니다.

> 📖 자세한 단계별 실습 설명은 [`docs/step1_guide.md`](docs/step1_guide.md), 셀 복사용 안내는 [`docs/colab_step1.md`](docs/colab_step1.md) 를 보세요.

---

## 💡 어디서부터?

개발 지식이 없거나 입문 단계라면 **Step 1을 30분 정도** 먼저 돌려보세요.
데이터셋 시각화(`03`)만 봐도 "로봇이 데이터를 어떻게 배우는지" 감이 옵니다.
흥미가 생기면 Step 2에서 SO-100 로봇팔 DIY 키트를 사서 직접 조립 → 데이터 수집을 해보는 걸 강력 추천합니다.

## 🔗 참고 링크

- LeRobot GitHub: https://github.com/huggingface/lerobot
- LeRobot 문서: https://huggingface.co/docs/lerobot
- 공개 데이터셋/모델: https://huggingface.co/lerobot
- Rerun 시각화: https://rerun.io
