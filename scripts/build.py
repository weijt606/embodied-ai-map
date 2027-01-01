#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build every page from data/. `--check` fails if a page is out of date."""
import datetime, json, pathlib, re, sys
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
CATS = [("model", "模型", "Models"), ("dataset", "数据集", "Datasets"), ("simulator", "仿真器", "Simulators"),
        ("framework", "框架和工具", "Frameworks and tools"), ("hardware", "硬件和 SDK", "Hardware and SDKs")]
USE = {"yes": ("可商用", "Yes"), "conditional": ("有条件", "With conditions"), "no": ("不可商用", "No"), "unclear": ("不明确", "Unclear")}
SCOPE = {"code": ("代码", "Code"), "weights": ("权重", "Weights"), "data": ("数据", "Data"), "assets": ("资产", "Assets"), "hardware": ("硬件", "Hardware")}
LEVEL = {"ready": ("🟢 有现成权重", "🟢 Checkpoint available"), "tutorial": ("🔵 要先训练或微调", "🔵 Needs training or fine-tuning"),
         "sim": ("🟣 仿真", "🟣 Simulation"), "third": ("🟡 第三方实现", "🟡 Third-party"), "none": ("⚪ 未找到资料", "⚪ Nothing found")}
STATUS = {"active": ("活跃", "Active"), "slow": ("更新放缓", "Slow"), "stale": ("超过一年没更新", "No commits for a year"), "discontinued": ("据报道已停止运营", "Reported closed")}
LANGS = ["zh", "en"]
MOVING = re.compile(r"https://((www\.)?github\.com|raw\.githubusercontent\.com|huggingface\.co|hf\.co)/(?!.*/[0-9a-f]{40}([/#?]|$))")  # not pinned to a commit


def load():
    ps = [json.loads(p.read_text("utf-8")) for p in sorted((ROOT / "data/projects").glob("*.json"))]
    cs = [json.loads(p.read_text("utf-8")) for p in sorted((ROOT / "data/compat").glob("*.json"))]
    return ps, cs


def validate(ps, cs):
    bad, ids = [], {p["id"] for p in ps}
    def text(where, t):
        for l in LANGS:
            if not t.get(l): bad.append(f"{where}: missing {l}")
    for p in ps:
        w = p["id"]
        if p["category"] not in [c[0] for c in CATS]: bad.append(f"{w}: category")
        text(w + " summary", p["summary"])
        if not p["licenses"]: bad.append(f"{w}: no licence entry")
        for l in p["licenses"]:
            if l["scope"] not in SCOPE or l["commercial"] not in USE or not l["source"].startswith("https://"): bad.append(f"{w}: licence {l}")
            if bool(l["note"]["zh"]) != bool(l["note"]["en"]): bad.append(f"{w}: licence note in one language only")
            if l["commercial"] in ("unclear", "conditional") and not l["note"]["en"]: bad.append(f"{w}: {l['commercial']} licence needs a note")
            if MOVING.match(l["source"]): bad.append(f"{w}: pin the source to a commit: {l['source']}")
    for c in cs:
        for r in c["models"] + c["simulators"]:
            w = f"{c['id']}/{r['item']}"
            if r["level"] not in LEVEL or not r["source"].startswith("https://"): bad.append(w)
            if MOVING.match(r["source"]): bad.append(f"{w}: pin the source to a commit")
            if r["project"] and r["project"] not in ids: bad.append(f"{w}: unknown project")
            text(w, r["note"])
    return bad


def badge(label, text, color, dark, link):
    return f"[![{label}](https://img.shields.io/badge/{quote(label)}-{quote(text)}-{color}?style=for-the-badge&labelColor={dark})]({link})"


def switch(lang, name):
    """Language badges. English pages sit at the root; Chinese ones mirror them under zh/."""
    up = "../" * name.count("/"); here = name.rsplit("/", 1)[-1]
    if lang == "zh":
        row = [badge("ZH", "中文", "dc2626", "991b1b", here), badge("EN", "English", "2563eb", "1d4ed8", f"../{up}{name}")]
    else:
        row = [badge("EN", "English", "2563eb", "1d4ed8", here), badge("ZH", "中文", "dc2626", "991b1b", f"{up}zh/{name}")]
    if name == "README.md": row.append(badge("LICENSE", "MIT", "16a34a", "166534", ("../" if lang == "zh" else "") + "LICENSE"))
    else: row.append(badge("主页" if lang == "zh" else "HOME", "README", "0d9488", "0f766e", f"{up}README.md"))
    return "\n".join(row)


def status(p):
    if p.get("notice"): return p["notice"]["status"]
    s = p["snapshot"]; d = datetime.date.fromisoformat
    days = (d(s["date"]) - d(s["last_commit"])).days
    return "active" if days <= 180 else "slow" if days <= 365 else "stale"


def gains(history):
    """Newest snapshot against the latest one at least six days older; None until both exist."""
    d = datetime.date.fromisoformat
    if not history: return None
    new = history[-1]
    old = [h for h in history if (d(new["date"]) - d(h["date"])).days >= 6]
    if not old: return None
    old = old[-1]
    rows = [(i, n - old["stars"][i]) for i, n in new["stars"].items() if i in old["stars"]]
    return old["date"], new["date"], sorted(rows, key=lambda r: (-r[1], r[0]))


def banner(ps, lang):
    """Original line drawing of a robot arm: one joint per category, with its project count."""
    i = LANGS.index(lang); z = lang == "zh"
    font = "'PingFang SC','Noto Sans SC','Microsoft YaHei',sans-serif" if z else "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
    at = [(610, 196, 292), (715, 118, 62), (835, 190, 264), (955, 118, 62), (1075, 190, 264)]  # x, y, label y
    text = lambda x, y, size, s, extra="": f'<text x="{x}" y="{y}" font-size="{size}" {extra}>{s}</text>'
    sub = ["代码、权重、数据、硬件", "分别能不能商用，能配哪些机器人"] if z else ["Commercial use by code, weights, data", "and hardware, plus robot compatibility"]
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" role="img">',
         f'<title>{"具身智能地图" if z else "Embodied AI Map"}</title>',
         '<rect width="1200" height="320" rx="16" fill="#f6f4ee"/>', f'<g font-family="{font}" fill="#1f2937">',
         text(56, 142, 58 if z else 50, "具身智能地图" if z else "Embodied AI Map", 'font-weight="700"'),
         text(56, 192, 24, sub[0], 'fill="#4b5563"'), text(56, 224, 24, sub[1], 'fill="#4b5563"'),
         '<path d="M560 254H660" stroke="#1f2937" stroke-width="10" stroke-linecap="round"/>',
         '<path d="M610 250V196L715 118L835 190L955 118L1075 190L1122 132" fill="none" stroke="#1f2937" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
         '<path d="M1104 110L1122 132L1148 136M1104 110L1112 84M1148 136L1164 114" fill="none" stroke="#1f2937" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>']
    for (cid, zh, en), (x, y, ly) in zip(CATS, at):
        n = sum(p["category"] == cid for p in ps)
        label = {"framework": ("框架工具", "Frameworks"), "hardware": ("硬件", "Hardware")}.get(cid, (zh, en))[i]  # short enough for phones
        o += [f'<circle cx="{x}" cy="{y}" r="36" fill="#c2410c" stroke="#f6f4ee" stroke-width="5"/>',
              text(x, y + 12, 34, n, 'fill="#ffffff" font-weight="700" text-anchor="middle"'),
              text(x, ly, 29, label, 'font-weight="600" text-anchor="middle"')]
    return o + ["</g>", "</svg>"]


def pages(ps, cs, history):
    out = {}
    for i, lang in enumerate(LANGS):
        z = lang == "zh"; t = lambda zh, en: zh if z else en
        pre = "zh/" if z else ""
        counts = t("、", ", ").join(f"{t(c[1], c[2])} {sum(p['category'] == c[0] for p in ps)}" for c in CATS)
        o = [t("# Embodied AI Map 具身智能地图", "# Embodied AI Map"), "", switch(lang, "README.md"), "",
             t(f'<img src="../assets/banner-zh.svg" alt="具身智能地图，机械臂的五个关节对应五类项目：{counts}" width="100%">',
               f'<img src="assets/banner-en.svg" alt="Embodied AI Map, a robot arm with one joint per project category: {counts}" width="100%">'), "",
             t("盘点具身智能的软件和硬件项目，从开源做起：每个项目是什么、还在不在维护、代码、权重、数据和硬件分别能不能商用、能和哪些机器人一起用。",
               "A map of embodied AI software and hardware, starting with open source: what each project is, whether it is maintained, whether its code, weights, data and hardware allow commercial use, and which robots it works with."), "",
             t(f"现有 {len(ps)} 个项目。", f"{len(ps)} projects so far."), "", t("## 从机器人开始找", "## Start from a robot"), ""]
        o += [f"- [{c['name']}](robots/{c['id']}.md) ({c['kind'][lang]})" for c in cs]
        o += ["", t("## 新增星标榜", "## Star gain ranking"), ""]
        board = gains(history)
        if board:
            by = {p["id"]: p for p in ps}; cat = {c[0]: t(c[1], c[2]) for c in CATS}
            o += [t(f"按 {board[0]} 到 {board[1]} 的净新增星数排列，取前 10 名。", f"Top 10 by net stars gained from {board[0]} to {board[1]}."), "",
                  t("| 名次 | 项目 | 类别 | 新增 | 总星数 |", "| Rank | Project | Category | Gained | Stars |"), "| ---: | --- | --- | ---: | ---: |"]
            o += [f"| {n} | [{by[pid]['name']}](https://github.com/{by[pid]['repo']}) | {cat[by[pid]['category']]} | {g:+,} | {by[pid]['snapshot']['stars']:,} |"
                  for n, (pid, g) in enumerate([r for r in board[2] if r[0] in by and r[1] > 0][:10], 1)]
        elif history:
            o.append(t(f"从 {history[0]['date']} 开始记录，约一周后公布第一期。", f"Recording started on {history[0]['date']}. The first ranking follows about a week later."))
        o += ["", t("星标反映关注度，不代表质量、安全或适用性。", "Stars show attention, not quality, safety or fit.")]
        for cid, zh, en in CATS:
            rows = sorted((p for p in ps if p["category"] == cid), key=lambda p: -p["snapshot"]["stars"])
            o += ["", f"## {t(zh, en)}", "", t("| 项目 | 简介 | 能否商用 | 状态 | 星数 |", "| Project | What it is | Commercial use | Status | Stars |"), "| --- | --- | --- | --- | ---: |"]
            for p in rows:
                use = "<br>".join(f"{SCOPE[l['scope']][i]}{t('：', ': ')}{USE[l['commercial']][i]}" for l in p["licenses"])
                o.append(f"| [{p['name']}](https://github.com/{p['repo']}) | {p['summary'][lang]} | {use} | {STATUS[status(p)][i]} | {p['snapshot']['stars']:,} |")
        o += ["", t("许可证原文、依据和矛盾之处见", "For licence names, sources and contradictions, see ") + f"[{t('许可证明细', 'licence details')}](licenses.md){t('。', '.')}", "",
              t("## 说明", "## Notes"), "",
              t("- “能否商用”是我们对许可证的理解，不是法律意见，使用前请读原文。标“可商用”的也要遵守署名等条款。", "- \"Commercial use\" is our reading of each licence, not legal advice. Read the original first. \"Yes\" still means following its terms, such as attribution."),
              t("- 收录标准：代码、权重、数据或硬件设计至少有一项公开。公开不等于开源：有些项目禁止商用，有些没写许可证，请看许可证明细。", "- We list projects that publish at least one of these: code, weights, data or hardware designs. Public does not always mean open source: some projects forbid commercial use and some state no licence; see the licence details."),
              t("- 我们没有逐一追查训练数据和底座模型的许可，只在发现问题时写明。", "- We do not trace the licences of all training data and base models; we note problems where we found them."),
              t("- 各类项目按星数排列，不代表推荐或质量排名。收录也不代表认可。", "- Projects are sorted by stars. That is not a recommendation or a quality ranking. Listing is not an endorsement."),
              t("- 兼容关系只说明文档里写了支持，不代表安全，也不代表我们实测过。机器人可能伤人，上电前请按厂商要求做好防护。", "- Compatibility means the documentation says so. It does not mean safe, or tested by us. Robots can injure people: follow the maker's safety instructions."),
              t("- 状态按仓库默认分支最后一次提交计算：半年内为活跃，半年到一年为更新放缓。", "- Status comes from the last commit on the default branch: active within six months, slow within a year."),
              t(f"- 星数和状态更新日期：{max(p['snapshot']['date'] for p in ps)}，每周自动更新。", f"- Stars and status updated: {max(p['snapshot']['date'] for p in ps)}, refreshed automatically every week."),
              t(f"- 许可证和兼容资料核实日期：{max(p['checked'] for p in ps)}。", f"- Licences and compatibility checked: {max(p['checked'] for p in ps)}."),
              t("- 各项目的名称和商标归其所有者，本项目与它们没有隶属或合作关系。", "- Names and trademarks belong to their owners. This project is not affiliated with them."),
              t("- 完整说明见[免责声明](DISCLAIMER.md)。", "- See the full [disclaimer](DISCLAIMER.md)."),
              "", t("发现错误或想推荐项目，见[贡献说明](CONTRIBUTING.md)。本仓库的代码、数据、文字和配图采用 [MIT 许可](../LICENSE)；被收录的项目各有自己的许可证，它们的名称和商标不在此许可范围内。", "To report a mistake or suggest a project, see [Contributing](CONTRIBUTING.md). The code, data, text and images in this repository are under the [MIT licence](LICENSE). The projects listed have their own licences, and their names and trademarks are not covered by ours.")]
        out[pre + "README.md"] = o
        out[f"assets/banner-{lang}.svg"] = banner(ps, lang)
        o = [f"# {t('许可证明细', 'Licence details')}", "", switch(lang, "licenses.md"), "", t("以下是我们对许可证的理解，不是法律意见，以原文为准。见[免责声明](DISCLAIMER.md)。", "This is our reading of each licence, not legal advice. The original text prevails. See the [disclaimer](DISCLAIMER.md)."), "", t("| 项目 | 范围 | 许可证 | 能否商用 | 说明 |", "| Project | Scope | Licence | Commercial use | Notes |"), "| --- | --- | --- | --- | --- |"]
        for p in sorted(ps, key=lambda p: p["name"].lower()):
            for l in p["licenses"]:
                lic = l["license"] if not z else {"Not stated": "未说明", "Varies by model": "各模型不同", "BSD-3-Clause (package metadata only)": "BSD-3-Clause（仅包元数据）", "Per package": "各软件包分别声明", "See model LICENSE": "见模型附带的 LICENSE"}.get(l["license"], l["license"])
                o.append(f"| {p['name']} | {SCOPE[l['scope']][i]} | [{lic}]({l['source']}) | {USE[l['commercial']][i]} | {l['note'][lang]} |")
        notes = [p for p in ps if p.get("notice")]
        if notes: o += ["", t("## 项目状态说明", "## Project status notes"), ""] + [f"- **{p['name']}**{t('：', ': ')}{p['notice'][lang]} [{t('来源', 'Source')}]({p['notice']['source']})" for p in notes]
        o += ["", t(f"核实日期：{max(p['checked'] for p in ps)}", f"Checked: {max(p['checked'] for p in ps)}")]
        out[pre + "licenses.md"] = o
        for c in cs:
            o = [f"# {c['name']}{t(' 能运行哪些模型？', ': which models run on it?')}", "", switch(lang, f"robots/{c['id']}.md"), "",
                 t("**本表中有现成权重的：**", "**Listed here with a ready checkpoint:** ") + t("、", ", ").join(r["item"] for r in c["models"] if r["level"] == "ready") + t("。", "."), "",
                 t("“有现成权重”指已公开用这款机器人（或同系列）的数据训练的权重，官方文档或脚本也写了怎么运行；不保证在你的任务上有效。", "\"Checkpoint available\" means weights trained on data from this robot (or its series) are public and official docs or scripts show how to run them. It does not mean they will work on your task."), "",
                 t("以下依据官方代码和文档，我们没有实测。“未找到资料”只表示在所列来源里没看到，不等于不能用。本表没有列出所有模型。", "Based on official code and documentation; we have not tested it. \"Nothing found\" means the linked source does not cover it, not that it cannot work. This list is not exhaustive.")]
            for key, zh, en in (("models", "模型", "Models"), ("simulators", "仿真器", "Simulators")):
                o += ["", f"## {t(zh, en)}", "", t("| 名称 | 支持程度 | 说明 | 依据 |", "| Name | Support | Details | Source |"), "| --- | --- | --- | --- |"]
                o += [f"| {r['item']} | {LEVEL[r['level']][i]} | {r['note'][lang]} | [{t('原文', 'Link')}]({r['source']}) |" for r in c[key]]
            o += ["", t("机器人可能伤人或损坏物品。实机运行前先仿真，准备好急停，并遵守厂商的安全要求。见[免责声明](../DISCLAIMER.md)。", "Robots can injure people and damage property. Simulate first, keep an emergency stop ready and follow the maker's safety instructions. See the [disclaimer](../DISCLAIMER.md).")]
            o += ["", t(f"核实日期：{c['checked']}", f"Checked: {c['checked']}")]
            out[f"{pre}robots/{c['id']}.md"] = o
    return {k: "\n".join(v) + "\n" for k, v in out.items()}


if __name__ == "__main__":
    ps, cs = load()
    history = json.loads((ROOT / "data/stars.json").read_text("utf-8"))
    bad = validate(ps, cs)
    if bad: sys.exit("\n".join(bad))
    old = []
    for name, body in pages(ps, cs, history).items():
        f = ROOT / name
        if "--check" in sys.argv:
            if not f.exists() or f.read_text("utf-8") != body: old.append(name)
        else:
            f.parent.mkdir(parents=True, exist_ok=True); f.write_text(body, "utf-8")
    if old: sys.exit("out of date: " + ", ".join(old))
    print(f"ok: {len(ps)} projects, {len(cs)} robots")
