#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build every page from data/. `--check` fails if a page is out of date."""
import datetime, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CATS = [("model", "模型", "Models"), ("dataset", "数据集", "Datasets"), ("simulator", "仿真器", "Simulators"),
        ("framework", "框架和工具", "Frameworks and tools"), ("hardware", "硬件和 SDK", "Hardware and SDKs")]
USE = {"yes": ("可商用", "Yes"), "conditional": ("有条件", "With conditions"), "no": ("不可商用", "No"), "unclear": ("不明确", "Unclear")}
SCOPE = {"code": ("代码", "Code"), "weights": ("权重", "Weights"), "data": ("数据", "Data"), "assets": ("资产", "Assets"), "hardware": ("硬件", "Hardware")}
LEVEL = {"ready": ("🟢 有现成权重", "🟢 Checkpoint available"), "tutorial": ("🔵 要先训练或微调", "🔵 Needs training or fine-tuning"),
         "sim": ("🟣 仿真", "🟣 Simulation"), "third": ("🟡 第三方实现", "🟡 Third-party"), "none": ("⚪ 未找到资料", "⚪ Nothing found")}
STATUS = {"active": ("活跃", "Active"), "slow": ("更新放缓", "Slow"), "stale": ("超过一年没更新", "No commits for a year"), "discontinued": ("已停止运营", "Discontinued")}
LANGS = ["zh", "en"]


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
            if l["commercial"] == "unclear" and not l["note"]["en"]: bad.append(f"{w}: unclear licence needs a note")
    for c in cs:
        for r in c["models"] + c["simulators"]:
            w = f"{c['id']}/{r['item']}"
            if r["level"] not in LEVEL or not r["source"].startswith("https://"): bad.append(w)
            if r["project"] and r["project"] not in ids: bad.append(f"{w}: unknown project")
            text(w, r["note"])
    return bad


def status(p):
    if p.get("notice"): return p["notice"]["status"]
    s = p["snapshot"]; d = datetime.date.fromisoformat
    days = (d(s["date"]) - d(s["last_commit"])).days
    return "active" if days <= 180 else "slow" if days <= 365 else "stale"


def pages(ps, cs):
    out = {}
    for i, lang in enumerate(LANGS):
        z = lang == "zh"; t = lambda zh, en: zh if z else en
        home, other = ("README.zh-CN.md", "README.md") if z else ("README.md", "README.zh-CN.md")
        pre = "zh/" if z else "en/"
        o = [t("# Embodied AI Map 具身智能地图", "# Embodied AI Map"), "", f"[{t('English', '简体中文')}]({other})", "",
             t("盘点具身智能的软件和硬件项目，从开源做起：每个项目是什么、还在不在维护、代码、权重、数据和硬件分别能不能商用、能和哪些机器人一起用。",
               "A map of embodied AI software and hardware, starting with open source: what each project is, whether it is maintained, whether its code, weights, data and hardware allow commercial use, and which robots it works with."), "",
             t(f"现有 {len(ps)} 个项目。", f"{len(ps)} projects so far."), "", t("## 从机器人开始找", "## Start from a robot"), ""]
        o += [f"- [{c['name']}]({pre}{c['id']}.md) ({c['kind'][lang]})" for c in cs]
        for cid, zh, en in CATS:
            rows = sorted((p for p in ps if p["category"] == cid), key=lambda p: -p["snapshot"]["stars"])
            o += ["", f"## {t(zh, en)}", "", t("| 项目 | 简介 | 能否商用 | 状态 | 星数 |", "| Project | What it is | Commercial use | Status | Stars |"), "| --- | --- | --- | --- | ---: |"]
            for p in rows:
                use = "<br>".join(f"{SCOPE[l['scope']][i]}{t('：', ': ')}{USE[l['commercial']][i]}" for l in p["licenses"])
                o.append(f"| [{p['name']}](https://github.com/{p['repo']}) | {p['summary'][lang]} | {use} | {STATUS[status(p)][i]} | {p['snapshot']['stars']:,} |")
        o += ["", t("许可证原文、依据和矛盾之处见", "For licence names, sources and contradictions, see ") + f"[{t('许可证明细', 'licence details')}]({pre}licenses.md){t('。', '.')}", "",
              t("## 说明", "## Notes"), "",
              t("- “能否商用”是我们对许可证的理解，不是法律意见，使用前请读原文。", "- \"Commercial use\" is our reading of each licence, not legal advice. Read the original first."),
              t("- 兼容关系只说明文档里写了支持，不代表安全，也不代表我们实测过。机器人可能伤人，上电前请按厂商要求做好防护。", "- Compatibility means the documentation says so. It does not mean safe, or tested by us. Robots can injure people: follow the maker's safety instructions."),
              t("- 状态按仓库默认分支最后一次提交计算：半年内为活跃，半年到一年为更新放缓。", "- Status comes from the last commit on the default branch: active within six months, slow within a year."),
              t(f"- 数据核实日期：{max(p['checked'] for p in ps)}。", f"- Data checked: {max(p['checked'] for p in ps)}."),
              t("- 各项目的名称和商标归其所有者，本项目与它们没有隶属或合作关系。", "- Names and trademarks belong to their owners. This project is not affiliated with them."),
              "", t("发现错误或想推荐项目，见[贡献说明](CONTRIBUTING.md)。本仓库采用 [MIT 许可](LICENSE)，被收录的项目各有自己的许可证。", "To report a mistake or suggest a project, see [Contributing](CONTRIBUTING.md). This repository is under the [MIT licence](LICENSE); the projects listed have their own licences.")]
        out[home] = o
        o = [f"# {t('许可证明细', 'Licence details')}", "", f"[{t('返回首页', 'Home')}](../{home})", "", t("| 项目 | 范围 | 许可证 | 能否商用 | 说明 |", "| Project | Scope | Licence | Commercial use | Notes |"), "| --- | --- | --- | --- | --- |"]
        for p in sorted(ps, key=lambda p: p["name"].lower()):
            for l in p["licenses"]:
                lic = l["license"] if not z else {"Not stated": "未说明", "Per package": "各软件包分别声明", "See model LICENSE": "见模型附带的 LICENSE"}.get(l["license"], l["license"])
                o.append(f"| {p['name']} | {SCOPE[l['scope']][i]} | [{lic}]({l['source']}) | {USE[l['commercial']][i]} | {l['note'][lang]} |")
        notes = [p for p in ps if p.get("notice")]
        if notes: o += ["", t("## 项目状态说明", "## Project status notes"), ""] + [f"- **{p['name']}**{t('：', ': ')}{p['notice'][lang]} [{t('来源', 'Source')}]({p['notice']['source']})" for p in notes]
        out[pre + "licenses.md"] = o
        for c in cs:
            o = [f"# {c['name']}{t(' 能运行哪些模型？', ': which models run on it?')}", "", f"[{t('返回首页', 'Home')}](../{home})", "",
                 t("**有现成权重的：**", "**With a ready checkpoint:** ") + t("、", ", ").join(r["item"] for r in c["models"] if r["level"] == "ready") + t("。其余要先用自己的数据训练或微调。", ". The others need training or fine-tuning on your own data first."), "",
                 t("以下依据官方代码和文档，我们没有实测。“未找到资料”只表示在所列来源里没看到，不等于不能用。", "Based on official code and documentation; we have not tested it. \"Nothing found\" means the linked source does not cover it, not that it cannot work.")]
            for key, zh, en in (("models", "模型", "Models"), ("simulators", "仿真器", "Simulators")):
                o += ["", f"## {t(zh, en)}", "", t("| 名称 | 支持程度 | 说明 | 依据 |", "| Name | Support | Details | Source |"), "| --- | --- | --- | --- |"]
                o += [f"| {r['item']} | {LEVEL[r['level']][i]} | {r['note'][lang]} | [{t('原文', 'Link')}]({r['source']}) |" for r in c[key]]
            o += ["", t(f"核实日期：{c['checked']}", f"Checked: {c['checked']}")]
            out[f"{pre}{c['id']}.md"] = o
    return {k: "\n".join(v) + "\n" for k, v in out.items()}


if __name__ == "__main__":
    ps, cs = load()
    bad = validate(ps, cs)
    if bad: sys.exit("\n".join(bad))
    old = []
    for name, body in pages(ps, cs).items():
        f = ROOT / name
        if "--check" in sys.argv:
            if not f.exists() or f.read_text("utf-8") != body: old.append(name)
        else:
            f.parent.mkdir(exist_ok=True); f.write_text(body, "utf-8")
    if old: sys.exit("out of date: " + ", ".join(old))
    print(f"ok: {len(ps)} projects, {len(cs)} robots")
