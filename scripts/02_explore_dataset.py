"""
02. 공개 데이터셋 탐색
========================
Hugging Face Hub에 공개된 LeRobot 데이터셋의 구조를 살펴봅니다.
전체를 내려받기 전에 "메타데이터"부터 확인하면 어떤 로봇이, 어떤 카메라로,
몇 개의 에피소드를 수집했는지 빠르게 파악할 수 있습니다.

로봇 데이터셋은 보통 다음이 시간축으로 묶여 있습니다:
  - observation.state  : 로봇 관절 각도/위치 (센서)
  - observation.images.* : 카메라 영상 프레임
  - action             : 로봇이 취해야 할 다음 동작 (라벨)

실행:
    python scripts/02_explore_dataset.py
    python scripts/02_explore_dataset.py --repo-id lerobot/aloha_sim_transfer_cube_human
"""

import argparse

from lerobot.datasets.lerobot_dataset import LeRobotDataset, LeRobotDatasetMetadata


def main() -> None:
    parser = argparse.ArgumentParser(description="LeRobot 공개 데이터셋 탐색")
    parser.add_argument(
        "--repo-id",
        default="lerobot/aloha_sim_transfer_cube_human",
        help="Hugging Face Hub의 데이터셋 repo id (예: lerobot/pusht)",
    )
    parser.add_argument(
        "--load-frame",
        action="store_true",
        help="첫 프레임을 실제로 다운로드해서 텐서 shape까지 확인 (데이터 일부 다운로드)",
    )
    args = parser.parse_args()

    print(f"\n🔎 데이터셋 메타데이터 조회: {args.repo_id}")
    print("   (전체 데이터를 받지 않고 요약 정보만 가져옵니다)\n")

    meta = LeRobotDatasetMetadata(args.repo_id)

    print(f"  로봇 타입      : {meta.robot_type}")
    print(f"  총 에피소드 수 : {meta.total_episodes}")
    print(f"  총 프레임 수   : {meta.total_frames}")
    print(f"  FPS            : {meta.fps}")
    print(f"  카메라 키      : {list(meta.camera_keys)}")
    print("\n  📐 특징(feature) 스키마:")
    for key, feat in meta.features.items():
        shape = feat.get("shape")
        dtype = feat.get("dtype")
        print(f"    - {key:<28} dtype={dtype!s:<10} shape={shape}")

    if args.load_frame:
        print("\n⬇️  첫 에피소드를 로드해서 실제 텐서 shape 확인 중...")
        dataset = LeRobotDataset(args.repo_id, episodes=[0])
        sample = dataset[0]
        print(f"  데이터셋 프레임 개수(에피소드0): {len(dataset)}")
        for key, value in sample.items():
            shape = tuple(value.shape) if hasattr(value, "shape") else value
            print(f"    - {key:<28} {shape}")

    print("\n✅ 완료! 이제 눈으로 보고 싶다면: python scripts/03_visualize_dataset.py")


if __name__ == "__main__":
    main()
