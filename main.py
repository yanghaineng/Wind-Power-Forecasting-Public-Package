"""Public package entrypoint (generic naming)."""

from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    print("Public package root:", root)
    print("Use protected_method_public/main.py for protected pipeline demo.")
    print("Use cleaning_models_public/main.py for cleaning baselines.")
    print("Use prediction_models_public/main.py for prediction baselines.")
    print("Use baseline_models_public/main.py for compact baseline demo.")


if __name__ == "__main__":
    main()
