"""Generic main entry for protected method public release."""

from train import train
from infer import infer
from evaluate import evaluate


def main():
    print("[Protected] start")
    train()
    infer()
    evaluate()
    print("[Protected] done")


if __name__ == "__main__":
    main()
