"""Tạo PNG và Excel tổng hợp. Cần matplotlib, openpyxl. Chạy python -X utf8 work/ve_dashboard.py."""
import csv
from collections import Counter

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

from tinh_so_lieu import ROOT, analyze

FOLDER = ROOT / "work/dashboard"
LABEL_FILE = ROOT / "work/3-labeling/labels.csv"
BG, PANEL, INK, MUTED = "#f1f5f9", "#ffffff", "#152f43", "#455e70"
TEAL, BLUE, GOLD = "#007f7a", "#3564ae", "#a65114"


def pct(n, d):
    return 100 * n / d


def rate(n, d):
    return f"{pct(n,d):.1f}%".replace(".", ",")


def main():
    data = analyze()
    with LABEL_FILE.open(encoding="utf-8-sig", newline="") as stream:
        sample = list(csv.DictReader(stream))
    counts_a = Counter(row["nhan_A"] for row in sample)
    all_active = data["active"][0]
    week1, week2 = data["compare_weeks"]
    _, wrote, revised, _, _, launch, _, _ = data["notebook"]
    completion = data["video"][1]
    pairs = data["video"][0]
    ret, ret_den, ret_sessions, *_ = data["retention"]
    qa, qa_all = data["chat"][:2]
    star, star_den = data["star"]
    act, act_den = data["activation"]
    kpis = [
        ("Học có dấu vết giá trị", star, star_den, "Xem ≥90% một video hoặc viết Sổ",
         f"16–22/11 {rate(week1[1],week1[0])}  ·  23–29/11 {rate(week2[1],week2[0])}"),
        ("Activation trong 7 ngày", act, act_den, "Có dấu vết giá trị trong ngày 0–6",
         f"Đủ 7 ngày theo dõi: {act_den}/{all_active} người"),
        ("Quay lại ở tuần 2", ret, ret_den, "Ngày 7–13 có ít nhất một dấu vết",
         f"Chỉ đếm mở phiên: {ret_sessions}/{ret_den} · {rate(ret_sessions,ret_den)}"),
        ("Cặp người × video xem hết", completion, pairs, "Độ phủ phát ≥90%, gộp đoạn trùng",
         f"Chỉ dùng tín hiệu cuối video: {rate(data['video'][2],pairs)}"),
        ("Người tự nhắn AI", qa, all_active, "Bỏ mẫu nút và tin cộc lốc nhận diện được",
         f"Tính mọi tin: {qa_all}/{all_active} · {rate(qa_all,all_active)}"),
        ("Người viết Sổ từ lúc ra mắt", wrote, launch, "Có bản viết lưu từ 17–29/11",
         f"Mở Sổ: {data['notebook'][0]}/{launch} · {rate(data['notebook'][0],launch)}"),
    ]
    plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK, "axes.labelcolor": MUTED,
                         "xtick.color": MUTED, "ytick.color": MUTED})
    fig = plt.figure(figsize=(16, 14), facecolor=BG)
    def caption(x, y, value, size=13, color=INK, weight="normal"):
        fig.text(x, y, value, fontsize=size, color=color, fontweight=weight)
    caption(.045, .952, "Preclass | Học trước buổi lớp", 30, INK, "bold")
    caption(.046, .926, "Winx  ·  07/10–29/11/2026, giờ Việt Nam  ·  593 người hoạt động  ·  [AI hỗ trợ dựng dashboard]", 13, MUTED)
    caption(.045, .889, "A. Tổng quan", 19, INK, "bold")
    for idx, (title, n, d, meaning, comparison) in enumerate(kpis):
        row, col = divmod(idx, 3)
        ax = fig.add_axes([.045 + col * .307, .761 - row * .111, .291, .103], facecolor=PANEL)
        ax.set(xticks=[], yticks=[])
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.text(.05, .80, title, fontsize=13, weight="bold", transform=ax.transAxes)
        ax.text(.05, .48, f"{rate(n,d)}   {n:,}/{d:,}".replace(",875", ".875").replace(",005", ".005"),
                fontsize=20, color=TEAL, weight="bold", transform=ax.transAxes)
        ax.text(.05, .27, meaning, fontsize=10.5, color=MUTED, transform=ax.transAxes)
        ax.text(.05, .10, comparison, fontsize=10, color=MUTED, transform=ax.transAxes)

    caption(.045, .612, "B. Hành vi theo tính năng", 19, INK, "bold")
    def chart(bounds, title):
        ax = fig.add_axes(bounds, facecolor=PANEL)
        ax.set_title(title, loc="left", pad=13, size=13, weight="bold")
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["left", "bottom"]].set_color("#d4dfe8")
        ax.grid(alpha=.18)
        ax.set_axisbelow(True)
        return ax

    ax = chart([.066, .367, .255, .199], "Video · Độ phủ của từng lượt")
    marks, counts = zip(*data["reach"].items())
    ax.plot(marks, [pct(n,pairs) for n in counts], marker="o", linewidth=2.2, color=TEAL)
    positions, reached = zip(*data["playback_position"].items())
    ax.lines[0].set_label("Độ phủ")
    ax.plot(positions, [pct(n,pairs) for n in reached], "--", color=BLUE, label="Vị trí đã tới")
    ax.set(xlim=(-3,103), ylim=(0,105), xlabel="% độ dài video", ylabel="% trong 4.875 cặp")
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    ax.xaxis.set_major_formatter(PercentFormatter(xmax=100))
    ax.yaxis.set_major_formatter(PercentFormatter(xmax=100))
    ax.annotate(f"{counts[1]:,}/{pairs:,}".replace(",", "."), (10, pct(counts[1],pairs)), (24,68),
                arrowprops={"arrowstyle":"-", "color": TEAL}, color=TEAL, fontsize=10)
    caption(.066, .320, "Độ phủ gộp đoạn trùng; vị trí có thể do tua.", 10, MUTED)
    caption(.066, .303, "Thiếu độ dài: 31 cặp được loại.", 10, MUTED)

    ax = chart([.378, .367, .247, .199], "Trợ giảng AI · Vị trí gửi tin")
    slots = data["chat_slots"]
    x, y, n = zip(*slots)
    ax.scatter(x=y, y=x, s=[10 + 2.4 * c for c in n], color=BLUE, alpha=.74)
    ax.set(xlabel="Phút trong bài · gom theo 2 phút", ylabel="Ngày học")
    caption(.378, .320, f"{sum(n)}/{data['chat'][4]} tin tự nhắn có ngày học và vị trí.", 10, MUTED)
    caption(.378, .303, "Chấm lớn tương ứng nhiều tin trong khoảng.", 10, MUTED)

    ax = chart([.680, .367, .277, .199], "Sổ hiểu bài · Từ ngày ra mắt")
    daily = list(data["notebook_daily"].values())
    days = list(range(17, 30))
    for series, name, color in zip(zip(*daily), ("Mở", "Có bản viết", "Xin review lại"), (BLUE, TEAL, GOLD)):
        ax.plot(days, series, ".-", linewidth=2, label=name, color=color)
    ax.set(xticks=[17, 19, 21, 23, 25, 27, 29], xlabel="Ngày trong tháng 11", ylabel="Số người")
    ax.legend(frameon=False, loc="upper left", fontsize=9)
    caption(.680, .320, f"{revised} người xin nhận xét bản viết từ lần 2.", 10, MUTED)
    caption(.680, .303, "Review lặp là proxy của việc sửa bản viết.", 10, MUTED)

    if sample:
        caption(.046, .278, f"Mẫu {len(sample)} tin theo nhãn A", 10, MUTED, "bold")
        label_chart = fig.add_axes([.207, .275, .26, .016])
        label_chart.axis("off")
        parts = (
            (counts_a["coc_loc"] + counts_a["ngoai_bai"], "#c7d3df"),
            (counts_a["bam_nut"] + counts_a["dap_ngan"], "#93aadb"),
            (counts_a["tu_hoi"], BLUE),
            (counts_a["hoi_sau"] + counts_a["neu_y_rieng"], TEAL),
        )
        offset = 0
        for count, color in parts:
            label_chart.barh(0, count, left=offset, color=color)
            offset += count
        label_chart.set_xlim(0, len(sample))
        caption(.480, .278, "  ·  ".join(f"{name} {count}" for name, (count, _) in zip(
            ("Cộc/ngoài bài", "Nút/đáp ngắn", "Tự hỏi", "Hỏi sâu/nêu ý"), parts)), 9.5, MUTED)
    caption(.045, .247, "C. Phân nhóm người dùng", 19, INK, "bold")
    caption(.046, .224, "Nhóm dựa trên số ngày hoạt động, tin tự nhập và phản hồi bạn học AI.", 11, MUTED)
    table_ax = fig.add_axes([.045, .075, .912, .130])
    table_ax.axis("off")
    labels = ["Nhóm", "Người / hoạt động", "Có dấu vết video", "Xem hết ≥1 video¹", "Tự nhắn AI", "Viết Sổ²"]
    def cell(n, d):
        return f"{n}/{d} ({rate(n,d)})"
    table_vals = [[name, cell(n, all_active), cell(v, n), cell(c, valid), cell(q, n), cell(w, nl)]
                  for name, (n, v, q, w, nl, c, valid) in data["segments"].items()]
    tbl = table_ax.table(cellText=table_vals, colLabels=labels, cellLoc="left", colLoc="left",
                         bbox=[0, 0, 1, 1])
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(12)
    for (row, col), entry in tbl.get_celld().items():
        entry.set_edgecolor(BG)
        entry.set_facecolor(INK if row == 0 else PANEL)
        entry.get_text().set_color("white" if row == 0 else INK)
        if row == 0 or col == 0:
            entry.get_text().set_fontweight("bold")
    caption(.046, .051, "¹ Trong nhóm người có dấu vết video biết độ dài.  ² Trong nhóm người hoạt động từ 17–29/11.", 10.5, MUTED)
    caption(.046, .028, "Độ phủ phát, bản viết và số tin là dấu vết hành vi. Chưa có phép đo hiểu bài trước lớp.", 10.5, MUTED)
    fig.savefig(FOLDER / "dashboard.png", dpi=145, facecolor=BG)
    plt.close(fig)

    wb = Workbook()
    wb.remove(wb.active)
    sheets = {
        "KPI": [["Chỉ số", "Tử số", "Mẫu số", "Tỷ lệ", "Định nghĩa", "So sánh"]]
        + [[title, n, d, rate(n,d), meaning, comparison] for title,n,d,meaning,comparison in kpis],
        "Video": [["Mốc (%)", "Cặp đạt độ phủ", "Cặp đã phát tới vị trí", "Cặp có độ dài"],
                  *[[p,c,data["playback_position"].get(p),pairs] for p,c in data["reach"].items()]],
        "Chat theo vị trí": [["Ngày học", "Mốc phút bắt đầu", "Số tin tự nhắn"], *slots],
        "Sổ theo ngày": [["Ngày", "Số người mở", "Số người viết", "Số người xin review lại"],
                         *[[d,*val] for d,val in data["notebook_daily"].items()]],
        "Phân nhóm": [labels, *table_vals],
    }
    if sample:
        label_counts = Counter((axis, row[axis]) for row in sample for axis in ("nhan_A", "nhan_B"))
        sheets["Mẫu nhãn AI"] = [["Bộ nhãn", "Nhãn", "Số tin", "Mẫu số"],
                                *[[axis,label,n,len(sample)] for (axis,label),n in sorted(label_counts.items())]]
    for name, rows in sheets.items():
        ws = wb.create_sheet(name)
        for row in rows:
            ws.append(row)
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        for cell in ws[1]:
            cell.fill = PatternFill("solid", fgColor="152F43")
            cell.font = Font(color="FFFFFF", bold=True)
        for vals in ws.columns:
            ws.column_dimensions[vals[0].column_letter].width = min(60, max(16, *(len(str(c.value)) + 2 for c in vals)))
            for cell in vals:
                cell.alignment = Alignment(vertical="center")
    wb.save(FOLDER / "dashboard.xlsx")


if __name__ == "__main__":
    main()
