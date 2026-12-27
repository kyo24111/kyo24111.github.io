"""巴工業（6309）Deep Research の HTML を組み立てる。

  python3 gen.py  →  ../261228_tomoe_engineering_deep_research.html

部品（svg/t/rect/arrow/compare_svg）は日東電工の gen.py を流用（データセクションと同じ型）。
本文は body.html、{{TOKEN}} をここの図に差し替える。数字の出典は body.html の Sources。
"""
import importlib.util
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "261228_tomoe_engineering_deep_research.html"
TPL = HERE.parent / "261110_nok_deep_research.html"
_s = importlib.util.spec_from_file_location("nitto_gen", HERE.parent / "261130_nitto_denko" / "gen.py")
G = importlib.util.module_from_spec(_s)
_s.loader.exec_module(G)
INK, MID, MUTED, LINE, FILL, FILL2 = G.INK, G.MID, G.MUTED, G.LINE, G.FILL, G.FILL2
svg, t, rect, arrow, DEFS, compare_svg = G.svg, G.t, G.rect, G.arrow, G.DEFS, G.compare_svg


def model_svg():
    """2つのエンジン：化学品商社と機械メーカー。"""
    b = [DEFS]
    # 化学品
    b.append(t(0, 14, "化学品事業（専門商社）— 売上466億円・営業利益39.7億円（FY10/2026）", 12.5, INK, weight=700))
    st = [("海外の素材メーカー", "欧米・アフリカ・中東・東欧", "ニッチで高シェアの品"),
          ("巴工業", "輸入・在庫・技術営業", "4万点以上を扱う"),
          ("国内外の顧客", "塗料・建材・半導体・自動車", "国内9割：海外1割")]
    cw, gap = 270, 36
    for i, (a, n, d) in enumerate(st):
        x = i * (cw + gap)
        on = i == 1
        b.append(rect(x, 26, cw, 70, INK if on else FILL, stroke=None if on else LINE, rx=6))
        b.append(t(x + cw / 2, 50, a, 13.5, "#fff" if on else INK, "middle", 700))
        b.append(t(x + cw / 2, 70, n, 11.5, "#ddd" if on else MID, "middle"))
        b.append(t(x + cw / 2, 87, d, 11, "#bbb" if on else MUTED, "middle"))
        if i:
            b.append(arrow(x - gap + 4, 61, x - 4, 61))
    b.append(t(0, 116, "儲けの源泉＝「どこから・何を仕入れるか」の目利きと、輸入に数週間〜数か月かかる品を在庫で持つ機能。粗利率21%", 11.5, MID))
    # 機械
    y0 = 146
    b.append(t(0, y0, "機械事業（メーカー）— 売上160億円・営業利益20.0億円（FY10/2026）", 12.5, INK, weight=700))
    st2 = [("設計・製造", "サガミ工場・湘南工場", "デカンタ型が主力"),
           ("納入（機械・装置・工事）", "下水処理場・石油化学・食品", "累計1万8,000台以上"),
           ("部品・修理（ストック）", "止まると工場が止まる", "機械売上の約6割")]
    for i, (a, n, d) in enumerate(st2):
        x = i * (cw + gap)
        on = i == 2
        b.append(rect(x, y0 + 12, cw, 70, INK if on else FILL, stroke=None if on else LINE, rx=6))
        b.append(t(x + cw / 2, y0 + 36, a, 13.5, "#fff" if on else INK, "middle", 700))
        b.append(t(x + cw / 2, y0 + 56, n, 11.5, "#ddd" if on else MID, "middle"))
        b.append(t(x + cw / 2, y0 + 73, d, 11, "#bbb" if on else MUTED, "middle"))
        if i:
            b.append(arrow(x - gap + 4, y0 + 47, x - 4, y0 + 47))
    b.append(t(0, y0 + 102, "儲けの源泉＝一度入れた機械の部品・修理が何十年も続くこと。粗利率39%で、化学品（21%）の約2倍", 11.5, MID))
    return svg(880, y0 + 112, "".join(b), "巴工業の2つの事業の稼ぎ方")


def sewage_svg():
    """どこの話か：下水処理場のどこに巴工業の機械が入るか。"""
    b = [DEFS]
    b.append(t(0, 14, "下水処理場の流れ（黒＝巴工業の主力製品が入る工程）", 12.5, INK, weight=700))
    water = ["下水", "最初沈殿池", "反応タンク", "最終沈殿池", "消毒・放流"]
    x, w, gap = 0, 140, 30
    for i, s in enumerate(water):
        xx = i * (w + gap)
        b.append(rect(xx, 30, w, 40, FILL, stroke=LINE, rx=5))
        b.append(t(xx + w / 2, 55, s, 12.5, MID, "middle", 700))
        if i:
            b.append(arrow(xx - gap + 3, 50, xx - 3, 50))
    b.append(t(0, 92, "沈殿池にたまる泥（汚泥）は水分が99%近い。これを減らさないと運べない・燃やせない", 11, MUTED))
    sludge = [("濃縮", "遠心濃縮機", True), ("脱水", "遠心脱水機（デカンタ）", True),
              ("乾燥", "超低温ベルト乾燥機（第三の柱）", False), ("焼却", "焼却炉の廃熱→バイナリー発電（第二の柱）", False)]
    w2, gap2 = 196, 26
    for i, (a, n, on) in enumerate(sludge):
        xx = i * (w2 + gap2)
        b.append(rect(xx, 108, w2, 64, INK if on else "#fff", stroke=INK, rx=5, dash=None if on else "4 3"))
        b.append(t(xx + w2 / 2, 134, a, 14, "#fff" if on else INK, "middle", 700))
        b.append(t(xx + w2 / 2, 156, n, 10.5, "#ddd" if on else MID, "middle"))
        if i:
            b.append(arrow(xx - gap2 + 3, 140, xx - 3, 140))
    b.append(t(0, 196, "実線の黒＝遠心分離機（売上の柱）。点線＝新しく育てている商品。東京の下水処理場1か所で約30台が動く（2022年 会社説明会）", 11, MUTED))
    return svg(890, 204, "".join(b), "下水処理場のどこに巴工業の機械が入るか")


def trend_svg():
    yrs = ["FY10/21", "FY10/22", "FY10/23", "FY10/24", "FY10/25", "FY10/26", "FY10/27予"]
    chem = [328, 342, 366, 391, 441, 466, 480]
    mach = [123, 114, 130, 130, 152, 160, 177]
    op = [28.4, 33.0, 40.5, 47.0, 53.5, 59.7, 65.5]
    b, x0, w, gap, h0, sc = [DEFS], 20, 46, 108, 260, 0.36
    b.append(t(0, 12, "売上高（積み上げ棒・億円）と営業利益（折れ線・億円）", 12, MID, weight=700))
    for i, y in enumerate(yrs):
        x = x0 + i * gap
        hc, hm = chem[i] * sc, mach[i] * sc
        last = i == len(yrs) - 1
        b.append(rect(x, h0 - hc, w, hc, "#999" if last else INK, rx=1))
        b.append(rect(x, h0 - hc - hm, w, hm, "#ccc" if last else "#777", rx=1))
        b.append(t(x + w / 2, h0 - hc - hm - 7, f"{chem[i] + mach[i]}", 11.5, INK, "middle", 700))
        b.append(t(x + w / 2, h0 + 16, y, 11, MID, "middle"))
    pts = " ".join(f"{x0 + i * gap + w / 2},{h0 - 20 - v * 2.2}" for i, v in enumerate(op))
    b.append(f'<polyline points="{pts}" fill="none" stroke="#444" stroke-width="2.2" stroke-dasharray="5 3"/>')
    for i, v in enumerate(op):
        cx, cy = x0 + i * gap + w / 2, h0 - 20 - v * 2.2
        b.append(f'<circle cx="{cx}" cy="{cy}" r="3.4" fill="#fff" stroke="#444" stroke-width="2"/>')
    b.append(t(x0 + 6 * gap + w + 8, h0 - 20 - op[-1] * 2.2 + 4, f"営業利益 {op[-1]}", 11, INK, weight=700))
    b.append(t(x0 + 6 * gap + w + 8, h0 - 20 - op[0] * 2.2 + 30, "", 11))
    b.append(f'<line x1="{x0 - 10}" y1="{h0}" x2="{x0 + 7 * gap - 20}" y2="{h0}" stroke="{LINE}" stroke-width="1"/>')
    b.append(rect(0, h0 + 30, 12, 12, INK) + t(18, h0 + 40, "化学品", 11, MID))
    b.append(rect(80, h0 + 30, 12, 12, "#777") + t(98, h0 + 40, "機械", 11, MID))
    b.append(t(150, h0 + 40, "FY10/27予は2026-12-11の会社予想（灰色）。営業利益は全社（調整額込み）", 11, MUTED))
    return svg(830, h0 + 50, "".join(b), "売上・営業利益の推移")


def chem_svg():
    """化学品の品目別売上 FY10/2025 → FY10/2026。"""
    rows = [("化成品関連（塗料・インキ・接着剤）", 104.8, 118.7, "有機"), ("鉱産関連（三酸化アンチモン等）", 139.2, 119.1, "無機"),
            ("工業材料関連（建材・耐火物）", 65.1, 78.8, "無機"), ("機能材料関連（半導体前工程）", 52.3, 60.8, "半導体"),
            ("電子材料関連（半導体後工程）", 43.7, 48.4, "半導体"), ("合成樹脂関連", 36.2, 38.6, "有機")]
    b, x0, sc, y = [DEFS], 250, 2.6, 30
    b.append(t(0, 12, "化学品事業の品目別売上（億円）。上の細い棒＝FY10/2025、下の太い棒＝FY10/2026", 12, MID, weight=700))
    for n, a, c, g in rows:
        b.append(t(x0 - 10, y + 17, n, 11.5, INK, "end"))
        b.append(rect(x0, y, a * sc, 8, "#bbb", rx=1))
        b.append(rect(x0, y + 11, c * sc, 16, INK, rx=1))
        d = c - a
        b.append(t(x0 + max(a, c) * sc + 8, y + 23, f"{c:.1f}（{'+' if d >= 0 else '−'}{abs(d):.1f}）・{g}", 11.5, INK, weight=700 if abs(d) > 13 else 400))
        y += 40
    b.append(t(0, y + 8, "鉱産関連だけが20億円減。中国の輸出規制で跳ねたアンチモン相場が下がり、競合の供給も戻った（2026-12-23 決算説明会資料）", 11, MUTED))
    return svg(820, y + 16, "".join(b), "化学品事業の品目別売上")


def holders_svg():
    """大株主の構図（2025-10-31）。"""
    rows = [("光通信グループ（3名義の合計）", 15.46, True), ("日本マスタートラスト信託（信託口）", 8.43, False),
            ("巴工業取引先持株会", 3.16, False), ("山口 温子", 3.14, False), ("野田 眞利子", 2.97, False),
            ("巴工業従業員持株会", 2.32, False), ("みずほ銀行", 1.67, False), ("土肥 幸子", 1.64, False)]
    return compare_svg("大株主の構図（2025年10月末・有価証券報告書。%は自己株式を除く発行済株式に対する割合）",
                       [(n, v, h) for n, v, h in rows], "%", 18,
                       "光通信グループ＝UH Partners 2（6.80%）＋光通信KK（6.43%）＋エスアイエル（2.23%）。2026-10-07時点の変更報告書では合計16.52%")


TOKENS = {
    "SVG_MODEL": model_svg, "SVG_SEWAGE": sewage_svg, "SVG_TREND": trend_svg, "SVG_CHEM": chem_svg,
    "SVG_HOLDERS": holders_svg,
    "SVG_MCAP": lambda: compare_svg("同業の時価総額（億円・株探 2026-12-28 閲覧時点）", [
        ("長瀬産業（化学品商社）", 5500, False), ("稲畑産業（化学品商社）", 2232, False), ("月島HD（水処理・遠心分離）", 1065, False),
        ("三菱化工機（遠心分離機）", 723, False), ("三洋貿易（化学品＋機械商社）", 652, False), ("巴工業", 593, True),
        ("日本精鉱（三酸化アンチモン）", 157, False)], "億円", 5800,
        "巴工業は2026-12-25終値2,000円×発行済29,649,600株。商社2社とは桁が違い、機械・小型商社とは同じ土俵"),
}


def price_js():
    rows = json.load(open(HERE / "data/price_weekly.json"))
    marks = {}
    for k, d in json.load(open(HERE / "data/moves.json")).items():
        marks[k] = next((r[0] for r in rows if r[0] >= d), rows[-1][0])
    return "window.PRICE_TM=" + json.dumps({"data": rows, "marks": marks, "cur": "¥"}, ensure_ascii=False) + ";"


def main():
    tpl = TPL.read_text()
    head = tpl[:tpl.index('<aside class="side-nav"')].replace("NOK Deep Research", "巴工業 Deep Research")
    head = re.sub(r"<title>.*?</title>", "<title>巴工業 — 遠心分離機メーカーと化学品商社の二刀流</title>", head, count=1)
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
