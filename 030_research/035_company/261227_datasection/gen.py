"""データセクション（3905）Deep Research の HTML を組み立てる。

  python3 gen.py  →  ../261227_datasection_deep_research.html

部品（svg/t/rect/arrow/compare_svg）は日東電工の gen.py を流用。本文は body.html、{{TOKEN}} をここの図に差し替える。
"""
import importlib.util
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "261227_datasection_deep_research.html"
TPL = HERE.parent / "261110_nok_deep_research.html"
_s = importlib.util.spec_from_file_location("nitto_gen", HERE.parent / "261130_nitto_denko" / "gen.py")
G = importlib.util.module_from_spec(_s)
_s.loader.exec_module(G)
INK, MID, MUTED, LINE, FILL, FILL2 = G.INK, G.MID, G.MUTED, G.LINE, G.FILL, G.FILL2
svg, t, rect, arrow, DEFS, compare_svg = G.svg, G.t, G.rect, G.arrow, G.DEFS, G.compare_svg


def model_svg():
    """GPUaaS の商流と資金の流れ。"""
    st = [("① お金を集める", "新株予約権・前受金・リース", "271億円／158億円／113億円"),
          ("② GPUを買う", "NVIDIA B200・B300", "発表済み13億ドル超"),
          ("③ 箱を借りる", "DC事業者の施設を賃借", "印西・シドニー・タイ"),
          ("④ 枠で貸す", "TAIZA で束ねて提供", "年1.35〜2.97億ドル×3〜5年")]
    b, cw, gap = [DEFS], 195, 26
    for i, (a, n, d) in enumerate(st):
        x = i * (cw + gap)
        b.append(t(x + cw / 2, 14, a, 12, MID, "middle", 700))
        b.append(rect(x, 24, cw, 76, INK, rx=5))
        b.append(t(x + cw / 2, 56, n, 13, "#fff", "middle", 700))
        b.append(t(x + cw / 2, 79, d, 10.5, "#ddd", "middle"))
        if i:
            b.append(arrow(x - gap + 3, 62, x - 3, 62))
    b.append(rect(0, 118, 883, 30, FILL, rx=5))
    b.append(t(12, 138, "借り手は実質1社ずつ。①〜③の支払いが先、④の入金は後。この時間差がリスクの根っこ", 12, INK, weight=700))
    b.append(t(0, 170, "自分で土地・建物・電気を持たず、GPUと運用ソフトだけで差を出すのが「ネオクラウド」。データセクションは箱も借りている", 11, MUTED))
    return svg(890, 178, "".join(b), "データセクションのGPUaaSの流れ")


def projects_svg():
    """3拠点の状況。"""
    rows = [("日本・千葉県印西市", "B300 5,080基 / 635台", "2026-07 サーバー搬入開始", "顧客と条件協議中。今期の売上予想にゼロ", "準備中"),
            ("豪州・シドニー SYD1", "B300 10,000基 / 1,250台", "2026-08-31 施設利用契約を解除", "特損31億円。代替物件を協議中", "白紙"),
            ("タイ", "B200 4,696基 / 587台", "2026-10-23 提供開始（推定）", "今期売上173億円のうち102億円はここ（推定）", "稼働")]
    b, y = [DEFS], 24
    b.append(t(0, 12, "拠点", 10.5, MUTED, weight=700) + t(205, 12, "GPU", 10.5, MUTED, weight=700) +
             t(385, 12, "いまの状態", 10.5, MUTED, weight=700) + t(740, 12, "段階", 10.5, MUTED, weight=700))
    for n, g, s, d, p in rows:
        b.append(rect(0, y, 880, 62, FILL, rx=5))
        b.append(t(12, y + 24, n, 13, INK, weight=700) + t(12, y + 45, d, 11, MID))
        b.append(t(205, y + 24, g, 12, INK))
        b.append(t(385, y + 24, s, 12, INK))
        on = p == "稼働"
        b.append(rect(740, y + 17, 120, 28, INK if on else "#fff", stroke=INK if on else LINE, rx=4) +
                 t(800, y + 36, p, 13, "#fff" if on else MID, "middle", 700))
        y += 72
    b.append(t(0, y + 10, "GPU数・台数は発表済みのサーバー購入契約。豪州の5.21億ドル分のサーバーをどうするかは未開示", 11, MUTED))
    return svg(890, y + 18, "".join(b), "3拠点のAIデータセンターの状況")


def guide_svg():
    """今期予想 1,622億円 → 173億円。"""
    b = [DEFS]
    items = [("追加受注案件（他社GPUの枠）", 799, "解約 → 手数料56億円だけに"),
             ("シドニー第1号＋拡張", 470, "施設の契約が解除"),
             ("国内第1号（印西）", 159, "今期の稼働見込みが立たず、予想から除外"),
             ("タイ第1号", 159, "10/23 稼働（推定）。102億円を見込む"),
             ("既存事業", 34, "チリ子会社の売却で縮小")]
    y, sc = 26, 0.55
    b.append(t(0, 12, "2026年5月15日の期初予想 1,622億円の内訳と、11月16日にどうなったか", 12, INK, weight=700))
    for n, v, d in items:
        b.append(t(250, y + 15, n, 12, INK, "end"))
        b.append(rect(258, y, v * sc, 22, INK, rx=2))
        b.append(t(258 + v * sc + 8, y + 15, f"{v}億円", 11.5, MID))
        b.append(t(258, y + 38, "→ " + d, 11, MUTED))
        y += 52
    b.append(rect(258, y + 6, 173 * sc, 22, "#c00", rx=2))
    b.append(t(250, y + 21, "修正後の通期予想", 12.5, INK, "end", 700))
    b.append(t(258 + 173 * sc + 8, y + 21, "173億円（−89.3%）", 12, INK, weight=700))
    b.append(t(0, y + 58, "売上は89%減、純利益は87億円の黒字予想から14.8億円の赤字へ。翌17日はストップ安。出典：2026-11-16 業績予想の修正に関するお知らせ", 11, MUTED))
    return svg(760, y + 66, "".join(b), "今期予想の内訳と下方修正")


def trend_svg():
    yrs = ["FY3/22", "FY3/23", "FY3/24", "FY3/25", "FY3/26", "FY3/27予"]
    rev = [16.9, 19.3, 22.3, 29.4, 336.1, 172.9]
    op = [0.8, -0.6, -2.2, -5.0, 35.4, 49.2]
    net = [0.0, -5.3, -12.6, -6.5, 28.0, -14.8]
    b, x0, w, gap, h0, sc = [DEFS], 20, 38, 108, 210, 0.52
    b.append(t(0, 12, "売上高（棒・億円）と営業利益／純利益（折れ線）", 12, MID, weight=700))
    for i, y in enumerate(yrs):
        x = x0 + i * gap
        hh = rev[i] * sc
        b.append(rect(x, h0 - hh, w, hh, INK if i < 5 else "#999", rx=2))
        b.append(t(x + w / 2, h0 - hh - 7, f"{rev[i]:,.0f}" if rev[i] > 100 else f"{rev[i]:.0f}", 11, INK, "middle", 700))
        b.append(t(x + w / 2, h0 + 16, y, 11, MID, "middle"))
    for vals, col, lab in ((op, "#444", "営業利益"), (net, "#aaa", "純利益")):
        pts = " ".join(f"{x0+i*gap+w/2},{h0-v*sc}" for i, v in enumerate(vals))
        b.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.2"/>')
        for i, v in enumerate(vals):
            b.append(f'<circle cx="{x0+i*gap+w/2}" cy="{h0-v*sc}" r="3.2" fill="{col}"/>')
        b.append(t(x0 + 5 * gap + w + 10, h0 - vals[-1] * sc + 4, f"{lab} {vals[-1]:+.1f}", 11, col, weight=700))
    b.append(f'<line x1="{x0-10}" y1="{h0}" x2="{x0+6*gap}" y2="{h0}" stroke="{LINE}" stroke-width="1"/>')
    b.append(t(0, h0 + 48, "FY3/26の売上336億円のうち305億円は、解約済みの「他社GPUの転売」。FY3/27予は2026-11-16 修正後", 11, MUTED))
    return svg(780, h0 + 56, "".join(b), "売上・利益の推移")


TOKENS = {
    "SVG_MODEL": model_svg, "SVG_PROJECTS": projects_svg, "SVG_GUIDE": guide_svg, "SVG_TREND": trend_svg,
    "SVG_MCAP": lambda: compare_svg("日本でGPUを貸す会社の体力（時価総額）", [
        ("NTT", 154000, False), ("KDDI", 118000, False), ("IIJ", 7250, False),
        ("さくらインターネット", 1210, False), ("データセクション", 371, True)], "億円", 160000,
        "データセクションは2026-12-25終値（821円×4,520万株）、ほかは2026-11-17終値ベースの概算"),
    "SVG_BACKLOG": lambda: compare_svg("発表済みのGPUサーバー購入契約（億ドル）", [
        ("豪州 Inventec B300 1,250台", 5.21, True), ("日本 Compal B300 635台", 3.25, True),
        ("タイ ASRock Rack B200 587台", 2.57, True), ("旧・日本 GIGA B200 625台", 2.72, False)], "億ドル", 6.0,
        "黒＝現行。GIGA分は48台を受領後、残りは協議中。合計13億ドル超＝1ドル160円で2,000億円超"),
}


def price_js():
    rows = [r for r in json.load(open(HERE / "data/price_weekly.json")) if r[0] >= "2021-12-01"]
    marks = {}
    for k, d in json.load(open(HERE / "data/moves.json")).items():
        marks[k] = next((r[0] for r in rows if r[0] >= d), rows[-1][0])
    return "window.PRICE_DS=" + json.dumps({"data": rows, "marks": marks, "cur": "¥"}, ensure_ascii=False) + ";"


def main():
    tpl = TPL.read_text()
    head = tpl[:tpl.index('<aside class="side-nav"')].replace("NOK Deep Research", "データセクション Deep Research")
    head = head.replace("</head>", "<style>\n" + (HERE / "extra.css").read_text() + "\n.t th,.t td{white-space:nowrap}\n</style>\n</head>", 1)
    foot = tpl[tpl.index('<footer class="snav-footer">'):tpl.index("</footer>") + len("</footer>")]
    body = (HERE / "body.html").read_text()
    for k, fn in TOKENS.items():
        body = body.replace("{{" + k + "}}", fn())
    assert not re.findall(r"\{\{[A-Z_]+\}\}", body)
    OUT.write_text(head + '<aside class="side-nav" id="sideNav" aria-label="目次"></aside>\n' + body + "\n" + foot +
                   f'\n<script>{price_js()}</script>\n<script src="../_shared/research_tabs.js" defer></script>\n'
                   '<script src="../../040_personal/0460_english/terms/terms.js" defer></script>\n</body>\n</html>\n')
    print(OUT, OUT.stat().st_size)


if __name__ == "__main__":
    main()
