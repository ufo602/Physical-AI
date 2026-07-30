"""
03. 데이터셋 시각화 (Rerun)
=============================
로봇 데이터셋 한 에피소드를 Rerun.io 뷰어로 시각화합니다.
카메라 영상과 관절 상태(state)/동작(action) 수치가 시간축에 맞춰
어떻게 함께 흐르는지 눈으로 확인할 수 있습니다.

사전 설치:
    pip install rerun-sdk

실행 (로컬 PC, 창이 뜸):
    python scripts/03_visualize_dataset.py

실행 (헤드리스 서버/Colab → .rrd 파일로 저장 후 나중에 열기):
    python scripts/03_visualize_dataset.py --save episode.rrd

옵션:
    --repo-id : 데이터셋 (기본 lerobot/aloha_sim_transfer_cube_human)
    --episode : 볼 에피소드 번호 (기본 0)
    --save    : 창을 띄우는 대신 .rrd 파일로 저장 (헤드리스 환경용)
"""

import argparse

import rerun as rr

from lerobot.datasets.lerobot_dataset import LeRobotDataset


def main() -> None:
    parser = argparse.ArgumentParser(description="LeRobot 데이터셋 Rerun 시각화")
    parser.add_argument("--repo-id", default="lerobot/aloha_sim_transfer_cube_human")
    parser.add_argument("--episode", type=int, default=0)
    parser.add_argument("--save", default=None, help="헤드리스 환경: .rrd 파일 경로")
    args = parser.parse_args()

    print(f"⬇️  에피소드 {args.episode} 로드 중: {args.repo_id}")
    dataset = LeRobotDataset(args.repo_id, episodes=[args.episode])

    rr.init(f"lerobot_{args.repo_id}", spawn=(args.save is None))
    if args.save is not None:
        rr.save(args.save)
        print(f"💾 .rrd 파일로 저장합니다: {args.save}  (나중에 `rerun {args.save}` 로 열기)")

    print(f"🎞️  {len(dataset)} 프레임을 Rerun에 기록 중...")
    for i in range(len(dataset)):
        frame = dataset[i]
        rr.set_time_sequence("frame", i)

        for key, value in frame.items():
            if key.startswith("observation.images"):
                # (c, h, w) 텐서 → (h, w, c) 이미지
                img = (value.permute(1, 2, 0).numpy() * 255).astype("uint8")
                rr.log(key, rr.Image(img))
            elif key in ("observation.state", "action"):
                vec = value.flatten().tolist()
                # 관절별 값을 여러 시계열로 기록
                for j, v in enumerate(vec):
                    rr.log(f"{key}/joint_{j}", rr.Scalars(v))

    print("✅ 완료!")
    if args.save is None:
        print("   Rerun 뷰어 창에서 타임라인을 드래그하며 관찰해 보세요.")


if __name__ == "__main__":
    main()
