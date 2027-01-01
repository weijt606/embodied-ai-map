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
KIND = {"company": ("公司", "Company"), "research": ("高校或研究机构", "University or research institute"), "nonprofit": ("非营利组织", "Non-profit"),
        "team": ("社区或项目团队", "Community or project team"), "individual": ("个人", "Individual")}
SITE = "https://embodiedaimap.dev"  # the website that shows this data
LANGS = ["zh", "en"]
# Canonical name and one-line description. Reuse them word for word in the GitHub description and on any website.
NAME = ("具身智能地图", "Embodied AI Map")
TAGLINE = ("具身智能项目的双语地图：代码、权重、数据和硬件的许可证，以及机器人兼容情况。",
           "A bilingual map of embodied AI projects: licences for code, weights, data and hardware, plus robot compatibility.")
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
        if p.get("notice") and not p["notice"]["source"].startswith("https://"): bad.append(f"{w}: notice source")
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
    if name == "README.md":
        home = SITE + ("/zh/" if lang == "zh" else "/"); row.append(badge("WEBSITE", "embodiedaimap.dev", "0891b2", "0e7490", home))
        row.append(badge("LICENSE", "MIT", "16a34a", "166534", ("../" if lang == "zh" else "") + "LICENSE"))
        row.append(badge("ROBOTS", "兼容表" if lang == "zh" else "COMPATIBILITY", "d97706", "92400e", home + "robots/"))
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
    """Fill the project counts into assets/templates/banner-<lang>.svg."""
    svg = (ROOT / f"assets/templates/banner-{lang}.svg").read_text("utf-8")
    for cid, _, _ in CATS:
        svg = svg.replace("{{" + cid + "}}", str(sum(p["category"] == cid for p in ps)))
    if "{{" in svg: sys.exit(f"banner-{lang}.svg: unknown placeholder")
    return svg.rstrip("\n").split("\n")


def check_maintainers(ps, ms):
    ids = [m["id"] for m in ms]; used = {i for p in ps for i in p.get("maintainers", [])}
    bad = [f"{p['id']}: unknown or missing maintainer" for p in ps if not p.get("maintainers") or set(p["maintainers"]) - set(ids)]
    bad += [f"maintainer {m['id']}: bad type, name or url" for m in ms if m["type"] not in KIND or not all(m["name"].get(l) for l in LANGS) or not m["url"].startswith("https://")]
    return bad + [f"maintainer {i}: duplicate" for i in set(ids) if ids.count(i) > 1] + [f"maintainer {i}: no listed project" for i in ids if i not in used]


def maintainers(ps, ms, lang):
    i = LANGS.index(lang); t = lambda zh, en: zh if lang == "zh" else en
    cat = {c[0]: t(c[1], c[2]) for c in CATS}
    o = [f"# {t('维护方目录', 'Maintainers')}", "", switch(lang, "maintainers.md"), "",
         t("已收录项目由谁发布或维护，按英文名排序，不是排名，也不代表认可。合作项目可能还有其他参与方，这里没有全部列出。",
           "Who publishes or maintains the listed projects, in alphabetical order. This is not a ranking or an endorsement. Joint projects may have partners not listed here."), "",
         t("“类型”是我们按公开资料做的简单归类。名称链接到官网或 GitHub 主页。", "\"Type\" is our simple grouping from public information. Names link to an official site or GitHub page."), "",
         t("| 维护方 | 类型 | 已收录项目 |", "| Maintainer | Type | Listed projects |"), "| --- | --- | --- |"]
    for m in sorted(ms, key=lambda m: m["name"]["en"].lower()):
        own = sorted((p for p in ps if m["id"] in p["maintainers"]), key=lambda p: p["name"].lower())
        links = "<br>".join(f"[{p['name']}](https://github.com/{p['repo']}){t('（', ' (')}{cat[p['category']]}{t('，', ', ') + STATUS[p['notice']['status']][i].lower() if p.get('notice') else ''}{t('）', ')')}" for p in own)
        o.append(f"| [{m['name'][lang]}]({m['url']}) | {KIND[m['type']][i]} | {links} |")
    return o + ["", t("信息有误？见[贡献说明](CONTRIBUTING.md)。", "Something wrong? See [Contributing](CONTRIBUTING.md).")]


def pages(ps, cs, history, ms):
    out = {}
    for i, lang in enumerate(LANGS):
        z = lang == "zh"; t = lambda zh, en: zh if z else en
        pre = "zh/" if z else ""
        counts = t("、", ", ").join(f"{t(c[1], c[2])} {sum(p['category'] == c[0] for p in ps)}" for c in CATS)
        home = SITE + t("/zh/", "/"); new = "https://github.com/weijt606/embodied-ai-map/issues/new?template=suggest-project.yml"
        o = [t(f"# {NAME[0]} {NAME[1]}", f"# {NAME[1]}"), "", switch(lang, "README.md"), "",
             f'<a href="{home}">' + t(f'<img src="../assets/banner-zh.svg" alt="具身智能地图，机械臂的五个关节对应五类项目：{counts}" width="100%">',
               f'<img src="assets/banner-en.svg" alt="Embodied AI Map, a robot arm with one joint per project category: {counts}" width="100%">') + "</a>", "",
             TAGLINE[i], "",
             t("从开源项目做起，逐个说明：是什么、还在不在维护、代码、权重、数据和硬件分别能不能商用，能和哪些机器人一起用。",
               "Starting with open source, it shows what each project is, whether it is maintained, whether its code, weights, data and hardware allow commercial use, and which robots it works with."), "",
             t(f"现有 {len(ps)} 个项目。", f"{len(ps)} projects so far."), "",
             t(f"**推荐从网站开始看**：[embodiedaimap.dev]({home}) 展示本仓库的项目资料，可以在手机上打开，无需登录。", f"**We suggest starting on the website:** [embodiedaimap.dev]({home}) shows the project data in this repository. You can use it on a phone, without signing in."), "",
             t("| 栏目 | 内容 |", "| Section | What you will find |"), "| --- | --- |",
             t(f"| [项目]({home}#projects) | 搜索、筛选，并分别查看代码、权重、数据和硬件的许可 |", f"| [Projects]({home}#projects) | Search and filter, and check the terms for code, weights, data and hardware separately |"),
             t(f"| [机器人]({home}robots/) | 查某款机器人能用哪些模型和仿真平台，每条附来源 |", f"| [Robots]({home}robots/) | See which models and simulation platforms work with a robot, each with its source |"),
             t(f"| [星标榜]({home}stars/) | 每周记录的星标变化，不代表质量 |", f"| [Star gains]({home}stars/) | Star changes recorded each week, not a quality ranking |"),
             t(f"| [本周动态]({home}weekly/) | 看附来源的开源更新和使用前要留意的事 |", f"| [Weekly]({home}weekly/) | Read sourced updates on open projects and what to know before using them |"), "",
             t(f"想推荐项目，包括你自己的？[填写推荐表]({new})。不收取费用，所有项目都按[收录规则](CONTRIBUTING.md#收录规则)处理。", f"Know a project that belongs here, including your own? [Suggest it]({new}). There is no fee, and the [listing rules](CONTRIBUTING.md#rules-for-listings) apply to every project."), "",
             t("## 从机器人开始找", "## Start from a robot"), ""]
        o += [f"- [{c['name']}](robots/{c['id']}.md) ({c['kind'][lang]})" for c in cs]
        o += ["", t("## 新增星标榜", "## Star gain ranking"), ""]
        board = gains(history)
        if board:
            by = {p["id"]: p for p in ps}; cat = {c[0]: t(c[1], c[2]) for c in CATS}
            o += [t(f"按 {board[0]} 到 {board[1]} 的净增星标数排序，取前 10 名。", f"Top 10 by net stars gained from {board[0]} to {board[1]}."), "",
                  t("| 名次 | 项目 | 类别 | 新增 | 总星标数 |", "| Rank | Project | Category | Gained | Stars |"), "| ---: | --- | --- | ---: | ---: |"]
            o += [f"| {n} | [{by[pid]['name']}](https://github.com/{by[pid]['repo']}) | {cat[by[pid]['category']]} | {g:+,} | {by[pid]['snapshot']['stars']:,} |"
                  for n, (pid, g) in enumerate([r for r in board[2] if r[0] in by and r[1] > 0][:10], 1)]
        elif history:
            o.append(t(f"从 {history[0]['date']} 开始记录，约一周后公布第一期。", f"Recording started on {history[0]['date']}. The first ranking follows about a week later."))
        o += ["", t("星标反映关注度，不代表质量、安全或适用性。", "Stars show attention, not quality, safety or fit.")]
        for cid, zh, en in CATS:
            rows = sorted((p for p in ps if p["category"] == cid), key=lambda p: -p["snapshot"]["stars"])
            o += ["", f"## {t(zh, en)}", "", t("| 项目 | 简介 | 能否商用 | 状态 | 星标数 |", "| Project | What it is | Commercial use | Status | Stars |"), "| --- | --- | --- | --- | ---: |"]
            for p in rows:
                use = "<br>".join(f"{SCOPE[l['scope']][i]}{t('：', ': ')}{USE[l['commercial']][i]}" for l in p["licenses"])
                o.append(f"| [{p['name']}](https://github.com/{p['repo']}) | {p['summary'][lang]} | {use} | {STATUS[status(p)][i]} | {p['snapshot']['stars']:,} |")
        o += ["", t("许可证原文、依据和矛盾之处见", "For licence names, sources and contradictions, see ") + f"[{t('许可证明细', 'licence details')}](licenses.md){t('。', '.')}", "",
              t("想按公司、机构或个人查找，见[维护方目录](maintainers.md)。", "To browse by company, institution or person, see [maintainers](maintainers.md)."), "",
              t("## 说明", "## Notes"), "",
              t("- “能否商用”是我们对许可证的理解，不是法律意见，使用前请读原文。标“可商用”的也要遵守署名等条款。", "- \"Commercial use\" is our reading of each licence, not legal advice. Read the original first. \"Yes\" still means following its terms, such as attribution."),
              t("- 收录标准：代码、权重、数据或硬件设计至少有一项公开。公开不等于开源：有些项目禁止商用，有些没写许可证，请看许可证明细。", "- We list projects that publish at least one of these: code, weights, data or hardware designs. Public does not always mean open source: some projects forbid commercial use and some state no licence; see the licence details."),
              t("- 我们没有逐一追查训练数据和底座模型的许可，只在发现问题时写明。", "- We do not trace the licences of all training data and base models; we note problems where we found them."),
              t("- 各类项目按星标数排序，不代表推荐，也不代表质量高低。收录也不代表认可。", "- Projects are sorted by stars. That is not a recommendation or a quality ranking. Listing is not an endorsement."),
              t("- 兼容关系只说明文档里写了支持，不代表安全，也不代表我们实测过。机器人可能伤人，上电前请按厂商要求做好防护。", "- Compatibility means the documentation says so. It does not mean safe, or tested by us. Robots can injure people: follow the maker's safety instructions."),
              t("- 状态按仓库默认分支最后一次提交计算：半年内为活跃，半年到一年为更新放缓。", "- Status comes from the last commit on the default branch: active within six months, slow within a year."),
              t(f"- 星标数和状态更新日期：{max(p['snapshot']['date'] for p in ps)}，每周自动更新。", f"- Stars and status updated: {max(p['snapshot']['date'] for p in ps)}, refreshed automatically every week."),
              t(f"- 许可证和兼容资料核实日期：{max(p['checked'] for p in ps)}。", f"- Licences and compatibility checked: {max(p['checked'] for p in ps)}."),
              t("- 各项目的名称和商标归其所有者，本项目与它们没有隶属或合作关系。", "- Names and trademarks belong to their owners. This project is not affiliated with them."),
              t("- 完整说明见[免责声明](DISCLAIMER.md)。", "- See the full [disclaimer](DISCLAIMER.md)."),
              "", t("发现错误或想推荐项目，见[贡献说明](CONTRIBUTING.md)。本仓库的代码、数据、文字和配图采用 [MIT 许可](../LICENSE)；被收录的项目各有自己的许可证，它们的名称和商标不在此许可范围内，本项目的名称和网站 logo 也不在内，见[免责声明](DISCLAIMER.md)。", "To report a mistake or suggest a project, see [Contributing](CONTRIBUTING.md). The code, data, text and images in this repository are under the [MIT licence](LICENSE). The projects listed have their own licences, and their names and trademarks are not covered by ours. Nor are this project's own names and website logo; see the [disclaimer](DISCLAIMER.md)."),
              "", t("引用本项目时，请写明名称、网址 https://embodiedaimap.dev 和访问日期，或使用 [CITATION.cff](../CITATION.cff)。引用许可证或兼容结论时，请同时引用我们附的原始来源。", "To cite this project, give its name, the address https://embodiedaimap.dev and the date you accessed it, or use [CITATION.cff](CITATION.cff). For a licence or compatibility claim, also cite the original source we link to.")]
        out[pre + "README.md"] = o
        out[pre + "maintainers.md"] = maintainers(ps, ms, lang)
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
                 (t("**本表中有现成权重的：**", "**Listed here with a ready checkpoint:** ") + t("、", ", ").join(r["item"] for r in c["models"] if r["level"] == "ready") + t("。", ".")) if any(r["level"] == "ready" for r in c["models"]) else t("**官方资料里没有找到可用的公开权重。可以用自己的数据训练；社区可能有人公开权重，我们没有核实。**", "**We found no usable public checkpoint in official sources. You can train on your own data; community weights may exist, but we have not checked them.**"), "",
                 t("“有现成权重”指已公开用这款机器人（或同系列）的真实或仿真数据训练的权重，官方文档或脚本也点名了这份权重并写明怎么运行；不保证在你的任务上有效。", "\"Checkpoint available\" means weights trained on real or simulated data from this robot (or its series) are public and official docs or scripts name them and show how to run them. It does not mean they will work on your task."), "",
                 t("以下依据官方代码和文档，我们没有实测。“未找到资料”只表示在所列来源里没看到，不等于不能用。本表没有列出所有模型。", "Based on official code and documentation; we have not tested it. \"Nothing found\" means the linked source does not cover it, not that it cannot work. This list is not exhaustive.")]
            for key, zh, en in (("models", "模型", "Models"), ("simulators", "仿真平台", "Simulation platforms")):
                if not c[key]:
                    o += ["", f"## {t(zh, en)}", "", t("没有找到官方支持。", "We found no official support.")]
                    continue
                o += ["", f"## {t(zh, en)}", "", t("| 名称 | 支持程度 | 说明 | 依据 |", "| Name | Support | Details | Source |"), "| --- | --- | --- | --- |"]
                o += [f"| {r['item']} | {LEVEL[r['level']][i]} | {r['note'][lang]} | [{t('原文', 'Link')}]({r['source']}) |" for r in c[key]]
            o += ["", t("机器人可能伤人或损坏物品。实机运行前先仿真，准备好急停，并遵守厂商的安全要求。见[免责声明](../DISCLAIMER.md)。", "Robots can injure people and damage property. Simulate first, keep an emergency stop ready and follow the maker's safety instructions. See the [disclaimer](../DISCLAIMER.md).")]
            o += ["", t(f"核实日期：{c['checked']}", f"Checked: {c['checked']}")]
            out[f"{pre}robots/{c['id']}.md"] = o
    return {k: "\n".join(v) + "\n" for k, v in out.items()}


if __name__ == "__main__":
    ps, cs = load()
    history = json.loads((ROOT / "data/stars.json").read_text("utf-8"))
    ms = json.loads((ROOT / "data/maintainers.json").read_text("utf-8"))
    bad = validate(ps, cs) + check_maintainers(ps, ms)
    if bad: sys.exit("\n".join(bad))
    old = []
    for name, body in pages(ps, cs, history, ms).items():
        f = ROOT / name
        if "--check" in sys.argv:
            if not f.exists() or f.read_text("utf-8") != body: old.append(name)
        else:
            f.parent.mkdir(parents=True, exist_ok=True); f.write_text(body, "utf-8")
    if old: sys.exit("out of date: " + ", ".join(old))
    print(f"ok: {len(ps)} projects, {len(cs)} robots")
