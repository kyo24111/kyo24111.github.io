"""SMC（6273）Deep Research の HTML を組み立てる。

  python3 gen.py  →  ../261226_smc_deep_research.html

部品（svg/t/rect/arrow/compare_svg）は日東電工の gen.py を流用。本文は body.html、{{TOKEN}} をここの図に差し替える。
"""
import importlib.util
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "261226_smc_deep_research.html"
TPL = HERE.parent / "261110_nok_deep_research.html"
_s = importlib.util.spec_from_file_location("nitto_gen", HERE.parent / "261130_nitto_denko" / "gen.py")
G = importlib.util.module_from_spec(_s)
_s.loader.exec_module(G)
INK, MID, MUTED, LINE, FILL, FILL2 = G.INK, G.MID, G.MUTED, G.LINE, G.FILL, G.FILL2
svg, t, rect, arrow, DEFS, compare_svg = G.svg, G.t, G.rect, G.arrow, G.DEFS, G.compare_svg


def air_svg():
    """空気の通り道。黒＝SMCの製品、灰＝SMCが作らないもの。"""
    st = [("① 圧縮する", "コンプレッサ", "SMCは作らない", 0), ("② きれいにする", "ドライヤ・フィルタ", "水分とチリを取る", 1),
          ("③ 圧力をそろえる", "FRL", "0.4〜0.7MPaに調整", 1), ("④ 向きを切り替える", "電磁弁", "電気信号で空気を右へ左へ", 1),
          ("⑤ 動かす", "シリンダ・グリッパ", "押す・引く・つかむ", 1)]
    b, cw, gap = [DEFS], 160, 25
    for i, (a, n, d, own) in enumerate(st):
        x = i * (cw + gap)
        b.append(t(x + cw / 2, 14, a, 12, MID, "middle", 700))
        b.append(rect(x, 24, cw, 74, INK if own else FILL2, rx=5))
        b.append(t(x + cw / 2, 56, n, 14, "#fff" if own else INK, "middle", 700))
        b.append(t(x + cw / 2, 78, d, 10.5, "#ddd" if own else MID, "middle"))
        if i:
            b.append(arrow(x - gap + 3, 61, x - 3, 61))
    b.append(t(0, 122, "黒＝SMCの製品。間をつなぐ継手・チューブ・センサもSMCが作るので、コンプレッサ以外は1社でそろう", 11, MUTED))
    return svg(900, 130, "".join(b), "圧縮空気が機械を動かすまでの流れ")


def fab_svg():
    """半導体装置のどこに入るか。"""
    b = [DEFS]
    b.append(rect(150, 40, 170, 120, "#fff", stroke=MID, rx=4) + t(235, 62, "搬送室", 12.5, INK, "middle", 700))
    b.append(rect(360, 40, 200, 120, "#fff", stroke=MID, rx=4) + t(460, 62, "処理チャンバー（真空）", 12.5, INK, "middle", 700))
    b.append(rect(400, 100, 120, 12, FILL2, stroke="#bbb") + t(460, 134, "ウエハ", 11, MUTED, "middle"))
    b.append(rect(185, 92, 100, 12, FILL2, stroke="#bbb") + t(235, 134, "ロボットアーム", 11, MUTED, "middle"))
    b.append(rect(325, 82, 30, 44, INK, rx=3))
    b.append(t(340, 24, "ゲートバルブ", 12, INK, "middle", 700) + arrow(340, 29, 340, 78, INK))
    b.append(rect(620, 40, 150, 50, INK, rx=4) + t(695, 62, "サーモチラー", 13, "#fff", "middle", 700) + t(695, 79, "冷却水で温度を一定に", 10.5, "#ddd", "middle"))
    b.append(arrow(618, 65, 564, 65, INK))
    b.append(rect(620, 110, 150, 50, INK, rx=4) + t(695, 132, "排気用の真空バルブ", 12.5, "#fff", "middle", 700) + t(695, 149, "チャンバーの空気を抜く", 10.5, "#ddd", "middle"))
    b.append(arrow(564, 135, 618, 135, INK))
    b.append(rect(0, 40, 110, 50, INK, rx=4) + t(55, 62, "電磁弁・継手", 12.5, "#fff", "middle", 700) + t(55, 79, "窒素・空気を送る", 10.5, "#ddd", "middle"))
    b.append(arrow(112, 65, 147, 65, INK))
    b.append(t(0, 188, "黒＝SMCの製品。模式図（実際の配置は装置ごとに違う）。半導体向けは「空気圧以外」の製品が多い（社長発言）", 11, MUTED))
    return svg(780, 196, "".join(b), "半導体製造装置の中のSMC製品")


def trend_svg():
    yrs = ["FY3/22", "FY3/23", "FY3/24", "FY3/25", "FY3/26", "FY3/27予"]
    rev = [7274, 8248, 7769, 7921, 8425, 10730]
    op = [2279, 2582, 1962, 1902, 1906, 2940]
    W, x0, base, top = 760, 40, 240, 30
    cw = (W - x0 - 20) / len(yrs)
    b = [DEFS]
    for g in (0, 4000, 8000, 12000):
        yy = base - (base - top) * g / 12000
        b.append(f'<line x1="{x0}" y1="{yy}" x2="{W-10}" y2="{yy}" stroke="{LINE}" stroke-width="0.8"/>' + t(x0 - 6, yy + 4, f"{g//1000}千" if g else "0", 10, MUTED, "end"))
    for i, (y, r, o) in enumerate(zip(yrs, rev, op)):
        cx = x0 + cw * i + cw / 2
        rh, oh = (base - top) * r / 12000, (base - top) * o / 12000
        p = "予" in y
        b.append(rect(cx - 32, base - rh, 30, rh, FILL2, stroke="#bbb" if p else None, dash="4 3" if p else None))
        b.append(rect(cx + 2, base - oh, 30, oh, "#666" if p else INK))
        b.append(t(cx - 17, base - rh - 5, f"{r:,}", 10.5, MID, "middle") + t(cx + 17, base - oh - 5, f"{o:,}", 10.5, INK, "middle", 700))
        b.append(t(cx, base + 16, y, 11, MID, "middle") + t(cx, base + 33, f"{o/r*100:.1f}%", 11.5, INK, "middle", 700))
    b.append(t(x0, base + 54, "灰＝売上、黒＝営業利益（億円）。下段＝営業利益率。FY3/27は会社予想（2026-11-13修正）", 11, MUTED))
    return svg(W, base + 62, "".join(b), "売上と営業利益の推移")


def quarter_svg():
    q = ["25/4-6", "25/7-9", "25/10-12", "26/1-3", "26/4-6", "26/7-9"]
    r = [2002, 2001, 2097, 2326, 2710, 2826]
    o = [445, 463, 468, 530, 740, 840]
    b, cw, base = [DEFS], 125, 190
    for i in range(6):
        cx = 20 + cw * i + cw / 2
        rh, oh = 150 * r[i] / 3000, 150 * o[i] / 3000
        b.append(rect(cx - 34, base - rh, 32, rh, FILL2) + rect(cx + 2, base - oh, 32, oh, INK))
        b.append(t(cx - 18, base - rh - 5, f"{r[i]:,}", 10.5, MID, "middle") + t(cx + 18, base - oh - 5, str(o[i]), 10.5, INK, "middle", 700))
        b.append(t(cx, base + 16, q[i], 11, MID, "middle") + t(cx, base + 33, f"{o[i]/r[i]*100:.1f}%", 11.5, INK, "middle", 700))
    b.append(t(20, base + 54, "四半期。灰＝売上、黒＝営業利益（億円）、下段＝営業利益率。出典：決算短信（株探の四半期集計）", 11, MUTED))
    return svg(780, base + 62, "".join(b), "四半期の売上と営業利益")


def share_svg():
    rows = [("日本", 62, 63), ("その他アジア", 54, 55), ("中華圏", 36, 43), ("北米", 33, 32), ("欧州", 22, 23), ("世界", 36, 39)]
    b, y = [DEFS], 8
    for n, v, old in rows:
        hl = n == "世界"
        b.append(t(100, y + 16, n, 12.5, INK, "end", 700 if hl else 400) + rect(112, y, 540, 22, FILL) + rect(112, y, 5.4 * v, 22, INK if hl else "#777"))
        b.append(f'<line x1="{112+5.4*old}" y1="{y-3}" x2="{112+5.4*old}" y2="{y+25}" stroke="#c00" stroke-width="2"/>')
        b.append(t(662, y + 16, f"{v}%（4年前 {old}%）", 12, INK, weight=700 if hl else 400))
        y += 34
    b.append(t(0, y + 8, "FY2025の空気圧機器シェア。赤線＝FY2021。会社公表で、算出元の説明はない。出典：2027年3月期2Q決算説明会資料", 11, MUTED))
    return svg(800, y + 16, "".join(b), "地域別の空気圧機器シェア")


def industry_svg():
    names = ["半導体", "電機", "自動車", "機械", "食品", "医療", "その他"]
    cols = ["#111", "#444", "#6f6f6f", "#969696", "#b8b8b8", "#d2d2d2", "#ebebeb"]
    data = [("連結", [20, 12, 17, 10, 7, 6, 28]), ("日本", [22, 10, 17, 10, 6, 5, 30]), ("北米", [13, 4, 20, 7, 12, 9, 35]),
            ("欧州", [9, 4, 11, 12, 13, 11, 40]), ("中華圏", [23, 24, 22, 11, 4, 4, 12]), ("他アジア", [35, 14, 15, 12, 3, 2, 19])]
    b = [DEFS]
    for i, (n, c) in enumerate(zip(names, cols)):
        b.append(rect(80 + i * 92, 0, 12, 12, c, stroke="#bbb") + t(97 + i * 92, 11, n, 11, MID))
    y = 26
    for n, vs in data:
        tot, x = sum(vs), 80
        b.append(t(70, y + 18, n, 12, INK, "end", 700 if n == "連結" else 400))
        for k, v in enumerate(vs):
            w = 660 * v / tot
            b.append(rect(x, y, w, 26, cols[k]))
            if v >= 4:
                b.append(t(x + w / 2, y + 18, str(v), 11, "#fff" if k < 4 else INK, "middle"))
            x += w
        y += 34
    b.append(t(0, y + 10, "業種別の売上構成（%、FY3/2026）。端数処理で合計が100にならない場合がある。出典：2026年3月期 決算説明会資料", 11, MUTED))
    return svg(760, y + 18, "".join(b), "地域ごとの業種別売上構成")


TOKENS = {"SVG_AIR": air_svg, "SVG_FAB": fab_svg, "SVG_TREND": trend_svg, "SVG_QUARTER": quarter_svg, "SVG_SHARE": share_svg,
          "SVG_INDUSTRY": industry_svg,
          "SVG_MARGIN": lambda: compare_svg("営業利益率を競合と比べる（直近通期）", [
              ("AirTAC（台湾）", 30.0, False), ("SMC", 22.6, True), ("IMI（英・調整後）", 20.0, False), ("CKD", 12.4, False),
              ("東証プライム 製造業 平均", 7.1, False)], "%", 34,
              "SMC・CKDはFY3/2026、AirTACとIMIはFY2025。利益の定義は各社で違う。平均はJPX 決算短信集計（合計ベース）")}


def price_js():
    rows = [r for r in json.load(open(HERE / "data/price_weekly.json")) if r[0] >= "2018-01-01"]
    marks = {}
    for k, d in json.load(open(HERE / "data/moves.json")).items():
        marks[k] = next((r[0] for r in rows if r[0] >= d), rows[-1][0])
    return "window.PRICE_SMC=" + json.dumps({"data": rows, "marks": marks, "cur": "¥"}, ensure_ascii=False) + ";"


def main():
    tpl = TPL.read_text()
    head = tpl[:tpl.index('<aside class="side-nav"')].replace("NOK Deep Research", "SMC Deep Research")
    head = head.replace('<link rel="stylesheet" href="../_shared/research_tabs.css">',
                        f'<style>\n{(HERE / "extra.css").read_text()}\n</style>\n<link rel="stylesheet" href="../_shared/research_tabs.css">')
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
