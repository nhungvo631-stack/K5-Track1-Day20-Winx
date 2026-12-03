import csv
from collections import Counter
from itertools import combinations
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
LABELS = ("coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng")


def read(name):
    with (FOLDER / name).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def score(title, pairs):
    count = sum(expected == predicted for expected, predicted in pairs)
    print(f"{title}: {count}/{len(pairs)} ({count / len(pairs):.1%})")


def main():
    hand = sorted(read("hand-labels.csv"), key=lambda row: int(row["stt"]))
    human = ["nhan_nguoi_1", "nhan_nguoi_2", "nhan_nguoi_3", "nhan_chot"]
    if len(hand) != 30 or len({r["ma_tin"] for r in hand}) != 30:
        raise SystemExit("Cần đúng 30 mã tin khác nhau trong phiếu tay.")
    if any(row.get(col) not in LABELS for row in hand for col in human):
        raise SystemExit("Cần đủ nhãn tay hợp lệ của ba người và nhãn chốt.")
    for left, right in combinations(human[:3], 2):
        score(f"{left} / {right}", [(row[left], row[right]) for row in hand])
    model = {row["ma_tin"]: row for row in read("model-phieu-30.csv")}
    full = [(row["nhan_chot"], model[row["ma_tin"]]["nhan_A_v1"]) for row in hand]
    score("V1 toàn bộ", full)
    score("V1 kiểm tra", full[15:])
    score("V2 kiểm tra", [(row["nhan_chot"], model[row["ma_tin"]]["nhan_A_v2"])
                          for row in hand[15:]])
    count = Counter(full)
    print("nhan_tay, " + ", ".join(LABELS))
    for expected in LABELS:
        print(expected + ", " + ", ".join(str(count[expected, pred]) for pred in LABELS))
    print("Tin lệch V1:")
    for row, (expected, pred) in zip(hand, full):
        if expected != pred:
            print(row["ma_tin"], expected, pred)


if __name__ == "__main__":
    main()
