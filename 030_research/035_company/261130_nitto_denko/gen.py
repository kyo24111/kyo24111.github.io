"""日東電工 Deep Research の HTML を組み立てる。

  python3 gen.py  →  ../261130_nitto_denko_deep_research.html

- 頭（CSS・パンくず・snav）と足（footer）は NOK ページから流用し、本文は body.html。
- body.html の {{TOKEN}} を、ここで作る SVG 図・株価データに差し替える。
- 数字の正本は research/A_*.md（事業・競合・商流）と research/C_financials.md（財務）。
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "261130_nitto_denko_deep_research.html"
TPL = HERE.parent / "261110_nok_deep_research.html"

INK, MID, MUTED, LINE, FILL, FILL2 = "#111", "#444", "#888", "#d8d8d8", "#f0f0f0", "#e2e2e2"
FONT = "font-family=\"'Noto Sans JP',sans-serif\""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, body, label):
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="{esc(label)}" '
            f'style="display:block;max-width:{w}px">{body}</svg>')


def t(x, y, s, size=12, color=INK, anchor="start", weight=400):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {FONT}>{esc(s)}</text>')


def rect(x, y, w, h, fill, stroke=None, rx=0, dash=None):
    st = f' stroke="{stroke}" stroke-width="1.2"' if stroke else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{max(w, 0)}" height="{h}" rx="{rx}" fill="{fill}"{st}{d}/>'


def arrow(x1, y1, x2, y2, color=MUTED, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.6"{d} '
            f'marker-end="url(#ah)"/>')


DEFS = (f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker></defs>')


# ---------------------------------------------------------------- 1 セグメント別の売上と営業利益（FY2026/3）
def seg_svg():
    rows = [("オプトロニクス", 5278, 1499, "28.4%", "光学フィルム・回路基板"),
            ("インダストリアルテープ", 3666, 517, "14.1%", "工業用・半導体工程テープ"),
            ("ヒューマンライフ", 1437, -50, "赤字", "核酸医薬・水処理膜・衛生材")]
    W, x0, span = 760, 220, 400
    b = [DEFS]
    b.append(rect(x0, 8, 14, 10, FILL2) + t(x0 + 20, 17, "売上収益", 11, MID))
    b.append(rect(x0 + 100, 8, 14, 10, INK) + t(x0 + 120, 17, "営業利益", 11, MID))
    y = 40
    for name, rev, op, m, sub in rows:
        b.append(t(0, y + 14, name, 13, INK, weight=700))
        b.append(t(0, y + 32, sub, 10.5, MUTED))
        rw = span * rev / 5500
        b.append(rect(x0, y, rw, 20, FILL2))
        b.append(t(x0 + rw + 8, y + 15, f"{rev:,}億円", 12, MID))
        ow = span * max(op, 0) / 5500
        b.append(rect(x0, y + 24, max(ow, 3) if op > 0 else 3, 20, INK if op > 0 else "#bbb"))
        lab = f"{op:,}億円（利益率 {m}）" if op > 0 else f"▲{abs(op)}億円（{m}）"
        b.append(t(x0 + (ow if op > 0 else 3) + 8, y + 39, lab, 12, INK, weight=700))
        y += 74
    b.append(t(0, y + 4, "FY2026/3（2025年4月〜2026年3月）。セグメント売上はセグメント間取引を含む。出典：有価証券報告書", 10.5, MUTED))
    return svg(W, y + 12, "".join(b), "セグメント別の売上収益と営業利益")


# ---------------------------------------------------------------- 2 6年の推移（売上・営業利益・利益率）
def trend_svg():
    yrs = ["FY21/3", "FY22/3", "FY23/3", "FY24/3", "FY25/3", "FY26/3", "FY27/3予"]
    rev = [7613, 8534, 9290, 9151, 10139, 10282, 11100]
    op = [938, 1323, 1472, 1391, 1857, 1836, 2000]
    mg = [12.3, 15.5, 15.8, 15.2, 18.3, 17.9, 18.0]
    W, H, x0, base, top = 760, 300, 40, 240, 30
    cw = (W - x0 - 20) / len(yrs)
    b = [DEFS]
    for g in (0, 4000, 8000, 12000):
        yy = base - (base - top) * g / 12000
        b.append(f'<line x1="{x0}" y1="{yy}" x2="{W - 10}" y2="{yy}" stroke="{LINE}" stroke-width="0.8"/>')
        b.append(t(x0 - 6, yy + 4, f"{g // 1000}千" if g else "0", 10, MUTED, "end"))
    pts = []
    for i, (y_, r, o, m) in enumerate(zip(yrs, rev, op, mg)):
        cx = x0 + cw * i + cw / 2
        rh = (base - top) * r / 12000
        oh = (base - top) * o / 12000
        dash = "4 3" if "予" in y_ else None
        b.append(rect(cx - 26, base - rh, 24, rh, FILL2, stroke="#bbb" if dash else None, dash=dash))
        b.append(rect(cx + 2, base - oh, 24, oh, INK if not dash else "#666"))
        b.append(t(cx - 14, base - rh - 5, f"{r:,}", 9.5, MID, "middle"))
        b.append(t(cx + 14, base - oh - 5, f"{o:,}", 9.5, INK, "middle", 700))
        b.append(t(cx, base + 16, y_, 10.5, MID, "middle"))
        b.append(t(cx, base + 32, f"{m}%", 10.5, INK, "middle", 700))
        pts.append((cx, m))
    b.append(t(x0, base + 50, "灰＝売上収益、黒＝営業利益（億円）。下段の％＝営業利益率。FY27/3は会社予想（2026-10-27時点）", 10.5, MUTED))
    b.append(rect(W - 220, 6, 12, 10, FILL2) + t(W - 204, 15, "売上収益", 10.5, MID))
    b.append(rect(W - 140, 6, 12, 10, INK) + t(W - 124, 15, "営業利益", 10.5, MID))
    return svg(W, base + 60, "".join(b), "売上収益と営業利益の推移")


# ---------------------------------------------------------------- 3 オプトロニクスへの利益集中
def opshare_svg():
    yrs = ["FY21/3", "FY22/3", "FY23/3", "FY24/3", "FY25/3", "FY26/3", "FY27/3予"]
    v = [86, 73, 87, 90, 93, 82, 71]
    W, H, x0 = 760, 210, 10
    cw = (W - 20) / len(v)
    b = [DEFS]
    for i, (y_, s) in enumerate(zip(yrs, v)):
        cx = x0 + cw * i + cw / 2
        h = 130 * s / 100
        b.append(rect(cx - 30, 150 - 130, 60, 130, FILL))
        b.append(rect(cx - 30, 150 - h, 60, h, INK if "予" not in y_ else "#666"))
        b.append(t(cx, 150 - h - 6, f"{s}%", 12, INK, "middle", 700))
        b.append(t(cx, 168, y_, 10.5, MID, "middle"))
    b.append(t(10, 196, "連結営業利益に占めるオプトロニクスの割合（セグメント利益÷連結営業利益、筆者計算）。FY27/3は会社予想ベース", 10.5, MUTED))
    return svg(W, 204, "".join(b), "オプトロニクスの利益シェア")


# ---------------------------------------------------------------- 4 普通の会社との比較（横棒）
def compare_svg(title, rows, unit, vmax, note):
    W, x0 = 760, 210
    span = W - x0 - 90
    b = [DEFS, t(0, 14, title, 12.5, INK, weight=700)]
    y = 30
    for name, val, hl in rows:
        b.append(t(x0 - 10, y + 15, name, 12, INK if hl else MID, "end", 700 if hl else 400))
        w = span * val / vmax
        b.append(rect(x0, y, w, 20, INK if hl else FILL2))
        b.append(t(x0 + w + 8, y + 15, f"{val}{unit}", 12, INK, weight=700 if hl else 400))
        y += 28
    b.append(t(0, y + 10, note, 10.5, MUTED))
    return svg(W, y + 18, "".join(b), title)


# ---------------------------------------------------------------- 5 商流（バリューチェーン）
def chain_svg():
    W, H = 900, 430
    cols = [(10, "① 素材", "樹脂・フィルム・金属"), (190, "② 日東電工", "機能材料・部材"),
            (370, "③ 部品・モジュール", "パネル・サスペンション"), (550, "④ 完成品", "スマホ・HDD・半導体"),
            (730, "⑤ ブランド／使う人", "仕様を決める")]
    cw = 160
    b = [DEFS]
    for x, h1, h2 in cols:
        hl = "日東" in h1
        b.append(rect(x, 0, cw, 44, INK if hl else FILL2, rx=4))
        b.append(t(x + cw / 2, 19, h1, 12.5, "#fff" if hl else INK, "middle", 700))
        b.append(t(x + cw / 2, 36, h2, 10.5, "#ddd" if hl else MID, "middle"))
    lanes = [
        ("ディスプレイ", ["PVAフィルム（クラレ）", "TAC・COP・アクリル"], ["偏光板・位相差フィルム", "OCA（光学粘着シート）"],
         ["パネルメーカー", "Samsung Display・LGD・BOE"], ["スマホ・PC・車載", "（組立はEMS）"], ["Apple・Samsung", "自動車メーカー"]),
        ("HDD", ["ステンレス・銅", "感光性ポリイミド（自社）"], ["CISFLEX™", "（回路付きサスペンション基板）"],
         ["サスペンション", "ニッパツ・TDK系（推定）"], ["HDD", "Seagate・WD・東芝"], ["データセンター", "AWS・Google・Microsoft"]),
        ("半導体", ["基材フィルム・粘着剤", "（モノマーから自社重合）"], ["工程用テープ", "＋貼付・UV装置（NEL）"],
         ["メモリ・OSAT", "の後工程ライン"], ["メモリ（HBM等）", "MLCC"], ["AIサーバー", "（GPU・HBM）"]),
    ]
    y = 64
    for lane, *cells in lanes:
        b.append(t(4, y - 4, lane, 11, MUTED, weight=700))
        for i, (x, *_rest) in enumerate(cols):
            a, c = cells[i]
            hl = i == 1
            b.append(rect(x, y, cw, 62, "#fff", stroke=INK if hl else LINE, rx=4))
            b.append(t(x + cw / 2, y + 26, a, 11.5, INK, "middle", 700))
            b.append(t(x + cw / 2, y + 44, c, 10, MID, "middle"))
            if i:
                b.append(arrow(x - 18, y + 31, x - 3, y + 31))
        y += 92
    # スペックインの矢印
    yy = y + 6
    b.append(f'<path d="M810,{y - 30} L810,{yy + 18} L270,{yy + 18} L270,{y - 30}" fill="none" stroke="{INK}" '
             f'stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#ah)"/>')
    b.append(t(540, yy + 36, "仕様の指定・材料の認定（スペックイン）：お金の流れは①→④でも、何を使うかは⑤が決める", 11, INK, "middle", 700))
    return svg(W, yy + 46, "".join(b), "日東電工の商流")


# ---------------------------------------------------------------- 6 チップと基板の違い（Arm/TSMC/日東）
def layers_svg():
    W = 760
    rows = [("設計する", "Arm・NVIDIA・Apple", "チップの中の回路（計算する「脳」）を設計", FILL2),
            ("作る（前工程）", "TSMC・Samsung", "シリコンウエハの上にナノメートルの回路を焼き付ける", FILL2),
            ("切る・包む（後工程）", "OSAT・メモリ会社", "ウエハを削って薄くし、切り分けて包む ← 日東の工程用テープが仮止め", "#fff"),
            ("つなぐ", "日東電工ほか", "チップや部品の間を、ペラペラの配線板で結ぶ（高精度基板・CISFLEX）", "#fff"),
            ("見せる", "日東電工ほか", "画面の光をそろえ、ガラスとパネルを貼り合わせる（偏光板・OCA）", "#fff")]
    b = [DEFS]
    y = 0
    for i, (step, who, what, f) in enumerate(rows):
        hl = "日東" in who or "日東" in what
        b.append(rect(0, y, 150, 46, INK if hl else FILL2, rx=4))
        b.append(t(75, y + 28, step, 12, "#fff" if hl else INK, "middle", 700))
        b.append(rect(158, y, W - 158, 46, "#fff", stroke=INK if hl else LINE, rx=4))
        b.append(t(172, y + 20, who, 12, INK, weight=700))
        b.append(t(172, y + 37, what, 11, MID))
        y += 54
    b.append(t(0, y + 8, "黒＝日東電工が関わる段。チップそのもの（シリコン）は作らない。作るのは「チップの周り」の材料", 10.5, MUTED))
    return svg(W, y + 16, "".join(b), "半導体と電子機器の中での日東電工の位置")


TOKENS = {
    "SVG_SEG": seg_svg,
    "SVG_TREND": trend_svg,
    "SVG_OPSHARE": opshare_svg,
    "SVG_CHAIN": chain_svg,
    "SVG_LAYERS": layers_svg,
    "SVG_MARGIN": lambda: compare_svg("営業利益率（直近通期）", [
        ("信越化学", 24.7, False), ("3M（GAAP）", 18.6, False), ("日東電工", 17.9, True),
        ("東証プライム 化学 平均", 9.2, False), ("リンテック", 7.9, False), ("東証プライム 製造業 平均", 7.1, False),
        ("住友化学", 6.5, False)], "%", 28, "日本企業はFY2026/3、3MはFY2025。平均はJPX 決算短信集計（合計ベース）"),
    "SVG_EQUITY": lambda: compare_svg("自己資本比率（借金の少なさ）", [
        ("日東電工", 79.6, True), ("信越化学", 78.7, False), ("リンテック", 75.1, False),
        ("東証プライム 化学 平均", 54.5, False), ("東証プライム 製造業 平均", 48.2, False), ("住友化学", 29.6, False),
        ("3M", 12.6, False)], "%", 95, "日東電工は借入金ゼロ（2026年3月末）。3Mは訴訟・分社で自己資本が薄い（筆者計算）"),
    "SVG_ROE": lambda: compare_svg("ROE（株主のお金でどれだけ稼いだか）", [
        ("日東電工", 12.2, True), ("信越化学", 10.4, False), ("東証プライム 製造業 平均", 7.7, False),
        ("リンテック", 6.9, False), ("住友化学", 6.4, False)], "%", 16, "借金なしで12%台。利益率の高さで稼いでいる"),
}


def price_json():
    rows = json.load(open(HERE / "data" / "price_weekly.json"))
    rows = [r for r in rows if r[0] >= "2020-01-01"]
    marks_raw = json.load(open(HERE / "data" / "moves.json"))
    dates = [r[0] for r in rows]
    marks = {}
    for k, d in marks_raw.items():
        prev = [x for x in dates if x <= d]
        marks[k] = prev[-1] if prev else dates[0]
    return "window.PRICE_NITTO=" + json.dumps({"data": rows, "marks": marks, "cur": "¥"}, ensure_ascii=False) + ";"


def main():
    tpl = TPL.read_text()
    head = tpl[:tpl.index('<aside class="side-nav"')]
    head = head.replace("<title>NOK Deep Research</title>", "<title>Nitto Denko Deep Research</title>")
    head = head.replace('<span class="c">NOK Deep Research</span>', '<span class="c">Nitto Denko Deep Research</span>')
    extra = (HERE / "extra.css").read_text()
    head = head.replace('<link rel="stylesheet" href="../_shared/research_tabs.css">',
                        f'<style>\n{extra}\n</style>\n<link rel="stylesheet" href="../_shared/research_tabs.css">')
    foot = tpl[tpl.index("<footer class=\"snav-footer\">"):tpl.index("</footer>") + len("</footer>")]
    body = (HERE / "body.html").read_text()
    for k, fn in TOKENS.items():
        body = body.replace("{{" + k + "}}", fn())
    left = re.findall(r"\{\{[A-Z_]+\}\}", body)
    assert not left, left
    html = (head + '<aside class="side-nav" id="sideNav" aria-label="目次"></aside>\n' + body + "\n" + foot +
            f"\n<script>{price_json()}</script>\n"
            '<script src="../_shared/research_tabs.js" defer></script>\n'
            '<script src="../../040_personal/0460_english/terms/terms.js" defer></script>\n</body>\n</html>\n')
    OUT.write_text(html)
    print(OUT, len(html))


if __name__ == "__main__":
    main()
