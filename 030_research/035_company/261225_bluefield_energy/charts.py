"""Bluefield Energy の図表。白背景（HTML用 fig/）とダーク（スライド用 slides/charts/）を同じ数字から出す。
  python3 charts.py            # 両方
数字の出典は 261225_bluefield_energy_deep_research.html の Sources。
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

H = Path(__file__).resolve().parent
LIGHT = dict(bg="#FFFFFF", fg="#111111", mu="#6b6b6b", gr="#E2E2E2", pn="#F5F5F5", ln="#C9C9C9", a="#111111", b="#C2571A", c="#9A9A9A", d="#2C6E8F", on="#FFFFFF", out=H / "fig")
DARK = dict(bg="#0D0E12", fg="#E8EAEF", mu="#9AA3B2", gr="#2E3440", pn="#171A21", ln="#3A4250", a="#2F97FF", b="#E07B39", c="#6B7385", d="#4CB782", on="#FFFFFF", out=H / "slides/charts")


def run(T):
    T["out"].mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": "Hiragino Sans", "font.size": 13, "text.color": T["fg"], "axes.labelcolor": T["mu"], "xtick.color": T["mu"], "ytick.color": T["mu"],
                         "axes.edgecolor": T["ln"], "figure.facecolor": T["bg"], "axes.facecolor": T["bg"], "savefig.facecolor": T["bg"]})

    def fig(w, h, clean=True):
        f, ax = plt.subplots(figsize=(w / 100, h / 100), dpi=160)
        for k in ("top", "right", "left"):
            ax.spines[k].set_visible(False)
        ax.set_yticks([])
        return f, ax

    def canvas(w, h):
        f = plt.figure(figsize=(w / 100, h / 100), dpi=160)
        ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, w); ax.set_ylim(h, 0); ax.axis("off")
        return f, ax

    def save(f, n, tight=True):
        if tight:
            f.tight_layout()
        f.savefig(T["out"] / f"{n}.png"); plt.close(f)

    def box(ax, x, y, w, h, head, body="", col=None, fill=None, hs=13, bs=11, solid=False):
        col = col or T["ln"]
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=7", fc=col if solid else (fill or T["pn"]), ec=col, lw=1.4))
        tc = T["on"] if solid else T["fg"]
        if body:
            n = body.count("\n") + 1
            tot = hs * 1.5 + n * bs * 1.65
            y0 = y + (h - tot) / 2
            ax.text(x + w / 2, y0 + hs * .8, head, ha="center", va="center", fontsize=hs * .72, weight="bold", color=tc)
            ax.text(x + w / 2, y0 + hs * 1.6 + n * bs * .82, body, ha="center", va="center", fontsize=bs * .72, color=tc if solid else T["mu"], linespacing=1.6)
        else:
            ax.text(x + w / 2, y + h / 2, head, ha="center", va="center", fontsize=hs * .72, weight="bold", color=tc, linespacing=1.5)

    def arr(ax, x0, y0, x1, y1, col=None, lab="", dy=-9, ls="-", lw=1.8, fs=11, ha="center"):
        ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", color=col or T["mu"], lw=lw, ls=ls, shrinkA=0, shrinkB=0, mutation_scale=13))
        if lab:
            ax.text((x0 + x1) / 2, (y0 + y1) / 2 + dy, lab, ha=ha, va="center", fontsize=fs * .72, color=col or T["mu"])

    # 1 単価の推移
    m = [f"{i}月" for i in range(4, 12)]
    p = [12.29, 12.53, 11.71, 10.25, 9.63, 5.79, 2.69, 2.80]
    f, ax = fig(1000, 430)
    ax.bar(range(8), p, .56, color=[T["a"]] * 5 + [T["b"]] * 3)
    ax.step([-.5, 4.5, 4.5, 7.5], [15, 15, 10, 10], color=T["c"], lw=2, ls="--")
    ax.text(-.45, 15.5, "上限価格 15円", fontsize=11, color=T["mu"]); ax.text(7.45, 10.5, "9月から上限10円", fontsize=11, color=T["mu"], ha="right")
    for i, v in enumerate(p):
        ax.text(i, v + .3, f"{v:.2f}", ha="center", fontsize=12, weight="bold")
    ax.set_xticks(range(8)); ax.set_xticklabels(m); ax.set_ylim(0, 17.5)
    save(f, "price")

    # 2 応札量÷募集量 と 収益参考値
    f, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.9), dpi=160)
    q = [30.9, 40.4, 51.5, 65.1, 73.4, 84.0, 92.4, 98.2]; r = [10.50, 10.72, 8.04, 6.60, 6.29, 3.68, 1.74, 1.78]
    for ax, v, t, c, fm in ((a1, q, "応札量 ÷ 募集量（%）", T["d"], "{:.0f}"), (a2, r, "単価 × 約定率（円/ΔkW・30分）", T["b"], "{:.1f}")):
        ax.bar(range(8), v, .6, color=c); ax.set_yticks([]); ax.set_xticks(range(8)); ax.set_xticklabels(m, fontsize=10.5); ax.set_ylim(0, max(v) * 1.15)
        for i, z in enumerate(v):
            ax.text(i, z + max(v) * .02, fm.format(z), ha="center", fontsize=11, weight="bold")
        ax.set_title(t, fontsize=12.5, loc="left", color=T["fg"], pad=10)
        for k in ("top", "right", "left"):
            ax.spines[k].set_visible(False)
    save(f, "supply")

    # 3 エリア別 4月→11月
    ar = [("関西", 13.28, 5.96), ("中国", 12.21, 4.38), ("北陸", 14.46, 3.36), ("九州", 12.13, 2.08), ("東北", 13.49, 1.97), ("中部", 14.59, 1.96), ("東京", 11.47, 1.19)]
    f, ax = fig(1000, 430)
    for i, (n, a, b) in enumerate(ar):
        y = len(ar) - i
        ax.plot([a, b], [y, y], color=T["ln"], lw=3, zorder=1); ax.scatter([a], [y], s=90, color=T["c"], zorder=2); ax.scatter([b], [y], s=110, color=T["b"], zorder=3)
        ax.text(-1.0, y, n, va="center", ha="right", fontsize=13); ax.text(a + .35, y, f"{a:.2f}", va="center", fontsize=11.5, color=T["mu"]); ax.text(b - .35, y, f"{b:.2f}", va="center", ha="right", fontsize=12, weight="bold")
        ax.text(17.2, y, f"{(b / a - 1) * 100:.0f}%", va="center", ha="right", fontsize=12, color=T["b"])
    ax.text(14, 8.0, "4月", ha="center", color=T["mu"], fontsize=12); ax.text(2, 8.0, "11月", ha="center", color=T["b"], fontsize=12, weight="bold")
    ax.set_xlim(-2.6, 17.4); ax.set_ylim(.4, 8.5); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
    save(f, "area")

    # 4 FIP認定の中身：出力と件数
    f, ax = fig(1000, 300)
    parts = [("太陽光", 1919, 2823, T["b"]), ("風力", 4097, 89, T["a"]), ("バイオマス", 848, 64, T["d"]), ("水力ほか", 402, 100, T["c"])]
    for y, k, tot, unit in ((1, 1, 7266, "MW"), (0, 2, 3076, "件")):
        x = 0
        for t in parts:
            w = t[k] / tot * 100
            ax.barh(y, w, .5, left=x, color=t[3], edgecolor=T["bg"], lw=1.5)
            if w > 9:
                ax.text(x + w / 2, y, f"{t[0]}\n{w:.0f}%", ha="center", va="center", fontsize=11, color=T["on"], weight="bold", linespacing=1.4)
            x += w
        ax.text(-1.5, y, f"{'出力' if k == 1 else '件数'}\n{tot:,}{unit}", ha="right", va="center", fontsize=12, linespacing=1.5)
    ax.set_xlim(-15, 101); ax.set_ylim(-.45, 1.45); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
    hx = [Rectangle((0, 0), 1, 1, color=t[3]) for t in parts]
    ax.legend(hx, [t[0] for t in parts], loc="upper center", bbox_to_anchor=(.55, -.02), ncol=4, frameon=False, fontsize=11)
    save(f, "fipmix")

    # 5 採用決定容量と目標
    f, ax = fig(1000, 430)
    x = [0, 2, 4, 6]; v = [50, 100, 150, 200]
    ax.bar(x, v, 1.1, color=T["a"])
    for i, z in zip(x, v):
        ax.text(i - (.35 if z == 200 else 0), z + 18, f"{z}", ha="center", weight="bold", fontsize=13)
    ax.plot([6, 21], [200, 575], color=T["c"], ls="--", lw=2); ax.scatter([21], [575], color=T["c"], s=60, zorder=3); ax.text(21, 490, "今のペースなら\n約575MW", ha="right", va="top", fontsize=12, color=T["mu"], linespacing=1.5)
    ax.plot([6, 21], [200, 1000], color=T["b"], lw=2); ax.scatter([21], [1000], color=T["b"], s=90, zorder=3); ax.text(20.4, 1000, "目標 1GW（1,000MW）", ha="right", va="center", fontsize=13, weight="bold", color=T["b"])
    ax.set_xticks([0, 2, 4, 6, 9, 15, 21]); ax.set_xticklabels(["2026\n6月", "8月", "10月", "12月", "2027\n3月", "9月", "2028\n3月"]); ax.set_ylim(0, 1100); ax.set_xlim(-1, 22)
    save(f, "capacity")

    # 6 1件あたり年間手数料
    f, ax = fig(1000, 300)
    rows = [("低圧の太陽光 1件\n（1円/kWhと仮定）", 6.3, T["a"]), ("低圧の蓄電池 1件・11月の市況\n（売上の10%と仮定）", 15.6, T["b"]), ("低圧の蓄電池 1件・4月の市況\n（売上の10%と仮定）", 91.8, T["c"])]
    for i, (n, z, c) in enumerate(rows):
        ax.barh(2 - i, z, .52, color=c); ax.text(z + 1.5, 2 - i, f"約{z:.0f}万円/年", va="center", fontsize=13, weight="bold"); ax.text(-1.5, 2 - i, n, ha="right", va="center", fontsize=11.5, linespacing=1.5)
    ax.set_xlim(-42, 118); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
    save(f, "unit")

    # 7 デジタルグリッドのセグメント
    f, axs = plt.subplots(1, 3, figsize=(10, 3.7), dpi=160)
    for ax, t, s, pr, c in ((axs[0], "電力取引（Power PF）", (54.2, 58.8), (35.3, 35.0), T["c"]), (axs[1], "再エネPF（PPAなど）", (4.5, 7.1), (1.2, 3.7), T["d"]), (axs[2], "調整力ほか（蓄電池）", (2.8, 5.2), (-2.45, 1.36), T["b"])):
        ax.bar([0, 1], s, .38, color=T["ln"]); ax.bar([.4, 1.4], pr, .38, color=c); mx = max(s)
        for i in (0, 1):
            ax.text(i, s[i] + mx * .03, f"{s[i]:.1f}", ha="center", fontsize=11, color=T["mu"]); ax.text(i + .4, max(pr[i], 0) + mx * .03, f"{pr[i]:.1f}" if pr[i] > 0 else f"▲{-pr[i]:.1f}", ha="center", fontsize=11.5, weight="bold", color=c if c != T["c"] else T["fg"])
        ax.set_ylim(min(0, min(pr)) * 1.15, mx * 1.2); ax.set_yticks([]); ax.set_xticks([.2, 1.2]); ax.set_xticklabels(["25/7期", "26/7期"]); ax.set_title(t, fontsize=12.5, loc="left", pad=12, color=T["fg"])
        ax.axhline(0, color=T["ln"], lw=1); ax.tick_params(length=0)
        for k in ("top", "right", "left", "bottom"):
            ax.spines[k].set_visible(False)
    save(f, "dg")

    # 8 IRR試算
    f, ax = fig(1000, 330)
    for i, (n, a, b) in enumerate([("東北", 13.3, 21.8), ("九州", 4.2, 20.9), ("東京", 3.5, 16.7), ("全国平均", 6.3, 15.0)]):
        y = 3 - i
        ax.plot([a, b], [y, y], color=T["ln"], lw=4, zorder=1); ax.scatter([a], [y], s=100, color=T["c"], zorder=2); ax.scatter([b], [y], s=120, color=T["d"], zorder=3)
        ax.text(a - .5, y, f"{a}%", ha="right", va="center", fontsize=12, color=T["mu"]); ax.text(b + .5, y, f"{b}%", va="center", fontsize=13, weight="bold"); ax.text(-1.5, y, n, ha="right", va="center", fontsize=13)
    ax.text(4.2, 3.75, "一次調整力＋卸だけ", color=T["mu"], fontsize=11.5, ha="left"); ax.text(17.5, 3.75, "複数の市場を最適化", color=T["d"], fontsize=11.5, weight="bold", ha="left")
    ax.set_xlim(-5, 25); ax.set_ylim(-.5, 4.1); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
    save(f, "irr")

    # 図A 電気とお金の流れ
    f, ax = canvas(1000, 520)
    box(ax, 20, 110, 190, 88, "太陽光・風力のオーナー", "低圧1件から\n特別高圧まで"); box(ax, 20, 222, 190, 88, "蓄電所のオーナー", "低圧・高圧\n自社の蓄電所も準備中")
    box(ax, 390, 110, 220, 200, "Bluefield Energy", "手続きの代行\n発電量・価格の予測\n入札と計画の提出\n充放電の制御\n精算", col=T["a"], solid=True, hs=16, bs=12)
    for i, (h, b) in enumerate([("卸電力市場", "電気そのものを売る"), ("需給調整市場", "ならす力を売る"), ("容量市場", "将来の供給力を売る")]):
        box(ax, 790, 100 + i * 76, 190, 64, h, b)
    arr(ax, 215, 160, 385, 160, T["a"], "電気・充放電の力"); arr(ax, 385, 262, 215, 262, T["b"], "売上 − 手数料", dy=14)
    arr(ax, 615, 160, 785, 160, T["a"], "まとめて入札"); arr(ax, 785, 262, 615, 262, T["b"], "売上", dy=14)
    box(ax, 20, 20, 190, 54, "国（FIPの補助）"); arr(ax, 115, 76, 115, 107, T["b"], "上乗せ", dy=0, ha="left")
    ax.texts[-1].set_x(124)
    box(ax, 200, 400, 270, 88, "電力小売会社", "BF Cloud（PPAの請求計算）\n北陸電力・SEE. が導入", col=T["d"]); box(ax, 530, 400, 270, 88, "他社のアグリゲーター", "BF Cloud アグリ（SaaS＋運用代行）\n2027年2月に初提供の予定", col=T["d"])
    arr(ax, 450, 313, 360, 397, T["d"]); arr(ax, 550, 313, 640, 397, T["d"]); ax.text(500, 366, "システムを売る", ha="center", fontsize=8.6, color=T["d"], weight="bold")
    ax.text(980, 30, "", ha="right"); ax.plot([640, 670], [40, 40], color=T["a"], lw=2); ax.text(676, 40, "電気の流れ", va="center", fontsize=8, color=T["mu"]); ax.plot([770, 800], [40, 40], color=T["b"], lw=2); ax.text(806, 40, "お金の流れ", va="center", fontsize=8, color=T["mu"])
    save(f, "flow", False)

    # 図B 低圧を束ねる
    f, ax = canvas(1000, 330)
    for i in range(21):
        x, y = 40 + (i % 7) * 42, 90 + (i // 7) * 46
        ax.add_patch(FancyBboxPatch((x, y), 32, 32, boxstyle="round,pad=0,rounding_size=4", fc=T["pn"], ec=T["d"], lw=1.4)); ax.plot([x + 6, x + 26], [y + 16, y + 16], color=T["d"], lw=1.2); ax.plot([x + 16, x + 16], [y + 6, y + 26], color=T["d"], lw=1.2)
    ax.text(183, 50, "低圧の蓄電池 49.5kW × 21か所", ha="center", fontsize=10, weight="bold"); ax.text(183, 258, "1か所では市場に入れない", ha="center", fontsize=9, color=T["mu"]); ax.text(183, 282, "（最低1MW＝1,000kW）", ha="center", fontsize=9, color=T["mu"])
    arr(ax, 345, 152, 425, 152, T["mu"]); box(ax, 435, 92, 190, 120, "アグリゲーター", "同じエリアで束ねる\n遠隔で一斉に動かす", col=T["a"], solid=True, hs=15, bs=12); arr(ax, 635, 152, 715, 152, T["mu"])
    box(ax, 725, 92, 235, 120, "約1,040kW の1つの電源", "需給調整市場に\n入札できる", col=T["b"], hs=15, bs=12)
    ax.text(530, 262, "2026年4月に解禁。12月時点で、低圧を束ねて\n市場で運用した実績の公表はまだどの会社にもない", ha="center", va="center", fontsize=9, color=T["b"], linespacing=1.6)
    save(f, "bundle", False)

    # 図C 止められる順番
    f, ax = canvas(1000, 300)
    for r, (lab, seq) in enumerate((("これまで", [("火力を下げる\n揚水で吸う", T["ln"], 0), ("バイオマスを\n下げる", T["ln"], 0), ("太陽光・風力\nFITもFIPも同じ順番", T["c"], 0)]), ("見直し後\n東北 26年度末〜\n九州 27年度初め〜", [("火力を下げる\n揚水で吸う", T["ln"], 0), ("バイオマスを\n下げる", T["ln"], 0), ("FITの\n太陽光・風力", T["b"], 1), ("FIPの\n太陽光・風力", T["d"], 1)]))):
        y = 40 + r * 135
        ax.text(80, y + 45, lab, ha="center", va="center", fontsize=9.5, weight="bold", linespacing=1.6)
        for i, (t, c, s) in enumerate(seq):
            x = 175 + i * 205; box(ax, x, y, 180 if not (r == 0 and i == 2) else 385, 90, t, col=c, solid=bool(s), hs=13)
            if i: arr(ax, x - 23, y + 45, x - 3, y + 45)
    ax.text(990, 18, "止める順番 →", ha="right", fontsize=8.6, color=T["mu"])
    save(f, "order", False)

    # 図D 1日の運用
    f, ax = canvas(1000, 300)
    st = [("前日の朝", "天気・発電量・\n市場価格を予測", 1), ("前日 10時まで", "卸市場へ入札\n30分ごと48コマ", 1), ("前日 午後", "需給調整市場へ\n入札", 1), ("当日", "時間前市場で直し\n充放電を実行", 0), ("後日", "計画とのずれを精算\nオーナーへ分配", 0)]
    ax.plot([60, 940], [70, 70], color=T["ln"], lw=3, zorder=0)
    for i, (a, b, k) in enumerate(st):
        x = 20 + i * 196; ax.scatter([x + 88], [70], s=130, color=T["a"] if k else T["b"], zorder=2); ax.text(x + 88, 38, a, ha="center", fontsize=10, weight="bold"); box(ax, x, 100, 176, 84, b, hs=12.5)
    ax.text(500, 240, "発電量が外れると「インバランス」の精算が出る。予測の精度がそのまま収益になる", ha="center", fontsize=10, color=T["b"])
    save(f, "day", False)

    # 図E 人のつながり
    f, ax = canvas(1000, 520)
    box(ax, 400, 215, 200, 90, "島田 孝文", "代表取締役・共同創業者", col=T["a"], solid=True, hs=17, bs=12)
    box(ax, 30, 40, 200, 74, "田代 将一朗", "大学（一橋）の同期\nアクセンチュア出身"); box(ax, 30, 222, 200, 76, "土田 拓也（CTO）", "会計系スタートアップの\n元同僚・5年ぶりに連絡"); box(ax, 30, 405, 200, 74, "黒木（人事）", "前職の元同僚\n社員5人未満の時に参加")
    box(ax, 400, 40, 200, 74, "常樂寺 宏行", "DeNAの元同僚\n副業から参加"); box(ax, 770, 40, 200, 74, "山田 憲晋（CDSO）", "DeNAの元同僚\n副業から参加")
    box(ax, 770, 222, 200, 76, "野田 翔", "取締役・共同創業者\n創業前に出会う", col=T["b"], solid=True, hs=15); box(ax, 400, 405, 200, 74, "手嶋 浩己（投資家）", "ベースフードにも投資\n退任後も定期的に会話")
    box(ax, 660, 405, 150, 74, "浜田 洋平", "自然電力の出身"); box(ax, 830, 405, 150, 74, "木下 暢", "マッキンゼーの出身")
    for a in ((400, 235, 235, 80), (400, 260, 235, 260), (400, 285, 235, 440), (500, 213, 500, 118), (500, 307, 500, 402)): arr(ax, *a, col=T["a"])
    arr(ax, 603, 77, 766, 77, T["d"], "紹介"); arr(ax, 766, 260, 604, 260, T["b"], "共同創業")
    arr(ax, 840, 301, 745, 402, T["c"], ls="--"); arr(ax, 890, 301, 905, 402, T["c"], ls="--"); ax.text(822, 382, "同じ会社の出身", ha="center", fontsize=7.8, color=T["mu"])
    save(f, "people", False)

    # 図F 立ち位置
    f, ax = canvas(1000, 520)
    ax.plot([90, 960], [260, 260], color=T["ln"], lw=1.4, zorder=0); ax.plot([525, 525], [40, 480], color=T["ln"], lw=1.4, zorder=0)
    for x, y, t, h in ((525, 24, "ソフトを売る（顧客が自分で運用）", "center"), (525, 502, "運用を引き受ける", "center"), (90, 240, "低圧・小口", "left"), (960, 240, "高圧・大型", "right")): ax.text(x, y, t, ha=h, va="center", fontsize=9.6, color=T["mu"], weight="bold")
    for x, y, w, h, t, b, c, s in ((150, 300, 250, 100, "Bluefield Energy", "低圧の太陽光＋地銀の販路\n請求システムも持つ", T["a"], 1), (270, 120, 230, 84, "Tensor Energy", "自社運用も代行も選べる\n低圧の申込み460MW", T["d"], 0), (590, 80, 240, 84, "Shizen Connect", "蓄電池・家庭用機器の\n制御システム", T["ln"], 0), (650, 330, 260, 100, "デジタルグリッド", "蓄電池250MW超\n（8月から低圧も受付）", T["b"], 0), (560, 180, 180, 60, "TIS", "PPAの料金計算", T["ln"], 0), (290, 425, 220, 60, "しろくま電力", "手数料0円（40kW以上の太陽光）", T["ln"], 0)):
        box(ax, x, y, w, h, t, b, col=c, solid=bool(s), hs=14, bs=11.5)
    save(f, "map", False)


for t in (LIGHT, DARK):
    run(t)
print("ok")
