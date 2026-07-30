"""
01. 설치 검증
=================
lerobot과 핵심 의존성이 제대로 설치됐는지, GPU를 쓸 수 있는지 확인합니다.

실행:
    python scripts/01_check_install.py
"""

import importlib
import sys


def check(name: str, import_path: str) -> bool:
    try:
        mod = importlib.import_module(import_path)
        version = getattr(mod, "__version__", "?")
        print(f"  ✅ {name:<16} (버전 {version})")
        return True
    except Exception as e:  # noqa: BLE001
        print(f"  ❌ {name:<16} → import 실패: {e}")
        return False


def main() -> int:
    print(f"\n🐍 Python: {sys.version.split()[0]}\n")

    print("📦 핵심 패키지 확인")
    ok = True
    ok &= check("lerobot", "lerobot")
    ok &= check("torch", "torch")
    ok &= check("numpy", "numpy")
    # 시뮬레이션/시각화는 선택 사항 — 없어도 경고만
    check("gymnasium", "gymnasium")
    check("rerun", "rerun")

    print("\n🖥️  하드웨어 확인")
    try:
        import torch

        if torch.cuda.is_available():
            print(f"  ✅ CUDA GPU 사용 가능: {torch.cuda.get_device_name(0)}")
        elif getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
            print("  ✅ Apple MPS(GPU) 사용 가능")
        else:
            print("  ⚠️  GPU 없음 → CPU로 동작합니다 (데이터 탐색/시각화는 OK, 학습·시뮬레이션은 느림)")
    except Exception as e:  # noqa: BLE001
        print(f"  ❌ torch 확인 실패: {e}")

    print()
    if ok:
        print("🎉 기본 설치 완료! 다음 단계: python scripts/02_explore_dataset.py")
        return 0
    print("⚠️  일부 패키지가 없습니다. `pip install lerobot` 를 다시 실행해 보세요.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
