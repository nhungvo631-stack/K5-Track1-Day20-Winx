"""Tính lại số liệu tổng hợp của lab từ CSV gốc. Chạy python -X utf8 work/tinh_so_lieu.py."""
import csv
import json
import random
import re
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START, LAUNCH, END = "2026-10-07", "2026-11-17", "2026-11-29"
CONTROL = {"dev", "labcoach-k3"}
BUTTON = re.compile(
    r"^\s*(?:giải thích giúp mình đoạn này trong bài giảng\s*[:：]|"
    r"vì sao mình chọn sai câu này\s*\?)", re.I
)
SHORT = re.compile(r"^(?:hi+|hello|hey|alo|ok(?:ay)?|ừ|ừm|dạ|chào(?: bạn| em| anh| chị)?|thanks|thank you|cảm ơn(?: bạn)?|test|[\W_]+)[\s.!?…]*$", re.I)


def read(number):
    path = next((ROOT / "data").glob(f"{number:02d}_*.csv"))
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def day(row):
    return (row.get("thoi_diem_vn") or row["tao_luc_vn"])[:10]


def button(row):
    return bool(BUTTON.match(row["cau_hoc_vien_viet"]))


def human_text(row):
    value = row["cau_hoc_vien_viet"].strip()
    return bool(value and not button(row) and not SHORT.fullmatch(value))


def coverage(pieces, duration):
    merged = []
    for left, right in sorted(pieces):
        left, right = max(0, left), min(right, duration)
        if left >= right:
            continue
        if merged and left <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], right)
        else:
            merged.append([left, right])
    return sum(right - left for left, right in merged)


def coverage_by_boundaries(pieces, duration):
    """Tính độ phủ bằng các khoảng giữa hai đầu mút, dùng để đối chiếu mẫu."""
    limit = Decimal(str(duration))
    intervals = [
        (max(Decimal(0), Decimal(str(left))), min(limit, Decimal(str(right))))
        for left, right in pieces
    ]
    boundaries = sorted({Decimal(0), limit, *(x for pair in intervals for x in pair if 0 < x < limit)})
    return sum(
        right - left for left, right in zip(boundaries, boundaries[1:])
        if any(a <= left and right <= b for a, b in intervals)
    )


def analyze():
    raw = {i: read(i) for i in range(1, 9)}
    learners = {row["ma_hv"]: row["nhom_lop"] for row in raw[1]}
    eligible = {person for person, group in learners.items() if group not in CONTROL}
    duration = {row["video"]: float(row["do_dai_giay"]) for row in raw[3] if row["do_dai_giay"]}
    behavior = (2, 4, 5, 6, 7, 8)

    def totals(ids, start, end, numbers=behavior):
        return {row["ma_hv"] for i in numbers for row in raw[i]
                if row["ma_hv"] in ids and start <= day(row) <= end}

    def period(start, end, ids=eligible):
        rows = {i: [row for row in raw[i] if row["ma_hv"] in ids and start <= day(row) <= end]
                for i in behavior}
        active = {row["ma_hv"] for events in rows.values() for row in events}
        active_days = defaultdict(set)
        for events in rows.values():
            for row in events:
                active_days[row["ma_hv"]].add(day(row))

        events = defaultdict(list)
        spans = defaultdict(list)
        for row in rows[4]:
            key = (row["ma_hv"], row["video"])
            events[key].append(row)
            for pair in filter(None, row["cac_doan_da_xem"].split(";")):
                a, b = pair.split("-")
                spans[key].append((float(a), float(b)))
        valid = {key for key in events if key[1] in duration}
        watched = {key: coverage(spans[key], duration[key[1]]) / duration[key[1]] for key in valid}
        finished = {key for key, fraction in watched.items() if fraction >= .90}
        ended = {key for key in valid if any(r["su_kien"] == "video_ended" for r in events[key])}
        viewers = {person for person, _ in events}
        valid_viewers = {person for person, _ in valid}
        finishers = {person for person, _ in finished}
        wrote = {row["ma_hv"] for row in rows[7] if row["hoc_vien_viet"].strip()}
        opened = {row["ma_hv"] for row in rows[8] if row["su_kien"] == "so_hieu_bai_opened"}
        revised = {row["ma_hv"] for row in rows[8] if row["su_kien"] == "so_hieu_bai_reviewed"
                   and row["che_do"] == "viet" and int(row["lan_nho_nhan_xet"] or 0) >= 2}
        asked = {row["ma_hv"] for row in rows[5] if human_text(row)}
        chatters = {row["ma_hv"] for row in rows[5]}
        sessions = Counter(row["ma_hv"] for row in rows[2] if row["su_kien"] == "session_started")
        return locals().copy()

    base = period(START, END)
    launch = period(LAUNCH, END)
    unfiltered = period(START, END, set(learners))
    active = base["active"]
    sessions = {row["ma_hv"] for row in base["rows"][2]}
    messages = base["rows"][5]
    typed = Counter(row["ma_hv"] for row in messages if not button(row))
    replies = Counter(row["ma_hv"] for row in messages if not button(row)
                      and row["kenh"] == "video_discussion_reply")
    segments = defaultdict(set)
    for person in active:
        days = len(base["active_days"][person])
        if days >= 3 and (typed[person] >= 3 or replies[person] >= 2):
            group = "Chủ động"
        elif days >= 3:
            group = "Học đều"
        else:
            group = "Ghé qua"
        segments[group].add(person)

    def feature_stats(ids):
        notebook_eligible = ids & launch["active"]
        return [len(ids), len(ids & base["viewers"]), len(ids & base["asked"]),
                len(ids & launch["wrote"]), len(notebook_eligible),
                len(ids & base["finishers"]), len(ids & base["valid_viewers"])]

    def window_row(start, end):
        p = period(start, end)
        value = p["finishers"] | p["wrote"]
        return [len(p["active"]), len(value), len(p["finished"]), len(p["valid"]),
                len(p["asked"]), len(p["wrote"])]

    end_date = date.fromisoformat(END)
    eligible_7 = {}
    eligible_14 = {}
    retention = set()
    retention_sessions = set()
    activated = set()
    for person, activity in base["active_days"].items():
        first = date.fromisoformat(min(activity))
        if first + timedelta(days=6) <= end_date:
            eligible_7[person] = first
        if first + timedelta(days=13) <= end_date:
            eligible_14[person] = first
            if any(7 <= (date.fromisoformat(d) - first).days <= 13 for d in activity):
                retention.add(person)
    for row in base["rows"][2]:
        person = row["ma_hv"]
        if person in eligible_14 and row["su_kien"] == "session_started":
            age = (date.fromisoformat(day(row)) - eligible_14[person]).days
            if 7 <= age <= 13:
                retention_sessions.add(person)
    opening_cohort = defaultdict(set)
    for person, first in eligible_7.items():
        opening_cohort[first].add(person)
    for first, ids in opening_cohort.items():
        p = period(first.isoformat(), (first + timedelta(days=6)).isoformat(), ids)
        activated.update(p["finishers"] | p["wrote"])

    notebook_daily = defaultdict(lambda: [set(), set(), set()])
    for row in launch["rows"][8]:
        idx = None
        if row["su_kien"] == "so_hieu_bai_opened":
            idx = 0
        if (row["su_kien"] == "so_hieu_bai_reviewed" and row["che_do"] == "viet"
                and int(row["lan_nho_nhan_xet"] or 0) >= 2):
            idx = 2
        if idx is not None:
            notebook_daily[day(row)][idx].add(row["ma_hv"])
    for row in launch["rows"][7]:
        if row["hoc_vien_viet"].strip():
            notebook_daily[day(row)][1].add(row["ma_hv"])
    notebook_days = [(date.fromisoformat(LAUNCH) + timedelta(days=i)).isoformat()
                     for i in range((end_date - date.fromisoformat(LAUNCH)).days + 1)]
    daily_sessions = Counter(day(row) for row in base["rows"][2] if row["su_kien"] == "session_started")
    session_hours = Counter(row["thoi_diem_vn"][11:13] for row in base["rows"][2]
                            if row["su_kien"] == "session_started")
    peaks = Counter((day(row), row["ngay_hoc"]) for row in base["rows"][4]
                    if row["su_kien"] == "video_opened")
    positions = Counter((int(row["ngay_hoc"]), (max(0, int(float(row["vi_tri_trong_video_giay"]))) // 120) * 2)
                        for row in messages if human_text(row) and row["ngay_hoc"].isdigit()
                        and row["vi_tri_trong_video_giay"])
    review_repeat = Counter(g for g in (row["ma_hv"] for row in launch["rows"][8]
                            if row["su_kien"] == "so_hieu_bai_reviewed"))
    samples = random.Random(20).sample(sorted(base["valid"]), 10)
    by_person = defaultdict(list)
    for row in messages:
        by_person[row["ma_hv"]].append(row)
    pro = sorted(segments["Chủ động"], key=lambda person: (len(by_person[person]), person))
    audit = []
    audit_matches = 0
    for person, video in samples:
        key = (person, video)
        length = duration[video]
        primary_seconds = round(base["watched"][key] * length, 3)
        check_seconds = coverage_by_boundaries(base["spans"][key], length)
        finished = key in base["finished"]
        check_finished = check_seconds >= Decimal("0.90") * Decimal(str(length))
        audit_matches += primary_seconds == round(float(check_seconds), 3) and finished == check_finished
        audit.append([person, video, length, primary_seconds, finished, key in base["ended"],
                      len(base["events"][key])])
    ended_mismatch = sorted(base["ended"] - base["finished"], key=lambda key: base["watched"][key])[:5]
    overlap = sorted(base["valid"], key=lambda key: (
        base["watched"][key] - sum(b - a for a, b in base["spans"][key]) / duration[key[1]]))[:5]
    ever = totals(eligible, "2026-01-01", "2026-12-31")
    unknown = {person for person, group in learners.items() if group == "(không ghi)"}
    strict = period(START, END, eligible - unknown)
    result = {
        "scope": [START, LAUNCH, END],
        "accounts": [len(learners), len(eligible), len(ever), len(eligible - ever),
                     len(unknown), len(unknown & ever), len(unknown & active)],
        "classes": Counter(learners.values()),
        "class_inactive": {g: [sum(v == g for v in learners.values()),
                               sum(learners[p] == g for p in ever)] for g in set(learners.values()) - CONTROL},
        "filter": [[len(p["active"]), len(p["chatters"]), len(p["rows"][5]), len(p["valid"]),
                    len(p["finished"]),len(p["asked"])] for p in (unfiltered, base, strict)],
        "active": [len(active), len(sessions), len(base["chatters"] - sessions), len(launch["active"]),
                   len(ever),len(totals(eligible, "2026-09-16", END)), len(base["chatters"] - sessions - base["viewers"])],
        "video": [len(base["valid"]), len(base["finished"]), len(base["ended"]),
                  len(base["ended"] - base["finished"]), len(base["watched"]) - len(base["ended"] | base["finished"]),
                  len(base["finishers"]), len(base["valid_viewers"]), len(base["events"]) - len(base["valid"]),
                  sum(any(r["su_kien"] == "video_opened" for r in ev) for ev in base["events"].values()),
                  sum(r["su_kien"] == "video_opened" for r in base["rows"][4]),
                  len(base["finished"] - base["ended"])],
        "reach": {pct: sum(value >= pct / 100 for value in base["watched"].values())
                  for pct in (0, 10, 25, 50, 75, 90, 95, 99)},
        "playback_position": {
            pct: sum(any(min(right, duration[key[1]]) >= pct * duration[key[1]] / 100
                         for _, right in base["spans"][key]) for key in base["valid"])
            for pct in (10, 25, 50, 75, 90, 95, 99)
        },
        "retention": [len(retention), len(eligible_14), len(retention_sessions),
                      sum(c >= 2 for c in base["sessions"].values()),
                      sum(len(days) >= 2 for days in base["active_days"].values())],
        "activation": [len(activated), len(eligible_7)],
        "star": [len(base["finishers"] | base["wrote"]), len(active)],
        "notebook": [len(launch["opened"]), len(launch["wrote"]), len(launch["revised"]),
                     len(launch["opened"] & launch["wrote"]), len(launch["wrote"] & launch["revised"]),
                     len(launch["active"]), len(review_repeat),
                     sum(bool(row["hoc_vien_viet"].strip()) for row in launch["rows"][7])],
        "notebook_daily": {d: list(map(len, notebook_daily[d])) for d in notebook_days},
        "chat": [len(base["asked"]), len(base["chatters"]), len(messages),
                 sum(button(row) for row in messages), sum(human_text(row) for row in messages),
                 len(base["asked"] & base["finishers"]), len(base["asked"] & base["valid_viewers"]),
                 len(base["finishers"] - base["asked"]), len(base["valid_viewers"] - base["asked"]),
                 sum(row["kenh"] == "video_discussion_reply" for row in messages)],
        "chat_slots": [[d, m, n] for (d, m), n in sorted(positions.items())],
        "chat_days": Counter(day(x) for x in messages if human_text(x)),
        "segments": {name: feature_stats(segments[name]) for name in ("Ghé qua", "Học đều", "Chủ động")},
        "controls": {g: [sum(r["ma_hv"] in learners and learners[r["ma_hv"]] == g
                             for r in unfiltered["rows"][i]) for i in (2, 4, 5, 6, 7, 8)]
                     for g in CONTROL | {"(không ghi)"}},
        "compare_weeks": [window_row("2026-11-16", "2026-11-22"), window_row("2026-11-23", END)],
        "sessions_peaks": [daily_sessions.most_common(8), session_hours.most_common(4), sum(daily_sessions.values())],
        "lesson_peaks": peaks.most_common(10),
        "audit": audit,
        "audit_agreement": [audit_matches, len(audit)],
        "ended_examples": [[*key, round(base["watched"][key], 4)] for key in ended_mismatch],
        "overlap_examples": [[*key, round(base["watched"][key], 4),
                              round(sum(b-a for a,b in base["spans"][key]) / duration[key[1]], 4)] for key in overlap],
        "pro_candidates": [[p, learners[p], len(base["active_days"][p]), len(by_person[p]), typed[p], replies[p],
                            sum(k[0] == p for k in base["finished"]), p in launch["wrote"]] for p in pro],
        "orphan": sorted({r["ma_hv"] for i in behavior for r in raw[i]} - set(learners)),
    }
    return result


if __name__ == "__main__":
    print(json.dumps(analyze(), ensure_ascii=False))
