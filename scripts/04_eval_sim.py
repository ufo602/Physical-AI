"""
04. 시뮬레이터에서 사전학습 정책 평가
=========================================
가상 로봇팔(MuJoCo 시뮬레이터)에서 이미 학습된 AI 정책(policy)을 구동하고,
로봇이 스스로 물건을 집는(예: 큐브 옮기기) 모습을 영상(mp4)으로 저장합니다.

이 스크립트는 lerobot의 `lerobot-eval` CLI를 감싸 실행합니다.
GPU가 있으면 훨씬 빠르지만, CPU에서도 (느리게) 동작합니다.

사전 설치 (시뮬레이터 포함):
    pip install "lerobot[aloha,pusht]"
    # 환경에 따라: pip install gym-aloha  또는  pip install gym-pusht

예시로 사용하는 사전학습 모델·환경:
    - 정책 : lerobot/act_aloha_sim_transfer_cube_human  (ACT, 큐브 옮기기)
    - 환경 : aloha / AlohaTransferCube-v0

실행:
    python scripts/04_eval_sim.py
    python scripts/04_eval_sim.py --n-episodes 5

결과 영상은 outputs/eval/ 아래에 저장됩니다.
"""

import argparse
import subprocess
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description="시뮬레이터에서 사전학습 정책 평가")
    parser.add_argument(
        "--policy-path",
        default="lerobot/act_aloha_sim_transfer_cube_human",
        help="Hub의 사전학습 정책 경로",
    )
    parser.add_argument("--env-type", default="aloha", help="시뮬 환경 타입 (aloha/pusht/xarm 등)")
    parser.add_argument("--task", default="AlohaTransferCube-v0", help="환경 태스크 이름")
    parser.add_argument("--n-episodes", type=int, default=2, help="평가할 에피소드 수")
    parser.add_argument("--out-dir", default="outputs/eval", help="영상/결과 저장 폴더")
    args = parser.parse_args()

    cmd = [
        "lerobot-eval",
        f"--policy.path={args.policy_path}",
        f"--env.type={args.env_type}",
        f"--env.task={args.task}",
        f"--eval.n_episodes={args.n_episodes}",
        f"--output_dir={args.out_dir}",
    ]

    print("▶️  실행 명령:")
    print("   " + " \\\n     ".join(cmd))
    print("\n(GPU 없으면 몇 분 걸릴 수 있습니다. 영상은", args.out_dir, "에 저장됩니다.)\n")

    try:
        subprocess.run(cmd, check=True)
    except FileNotFoundError:
        print("❌ `lerobot-eval` 명령을 찾을 수 없습니다. `pip install lerobot` 를 확인하세요.")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"❌ 평가 실행 실패 (exit {e.returncode}).")
        print("   시뮬레이터 의존성이 필요할 수 있습니다: pip install 'lerobot[aloha]'")
        sys.exit(e.returncode)

    print(f"\n✅ 완료! {args.out_dir} 폴더에서 결과 영상을 확인하세요.")


if __name__ == "__main__":
    main()
