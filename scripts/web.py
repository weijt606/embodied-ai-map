#!/usr/bin/env python3
"""Build the website into _site/ from the same data as the Markdown pages.

python3 scripts/web.py          build
python3 scripts/web.py --serve  build, then preview on http://127.0.0.1:8765
"""
import base64, functools, hashlib, html, http.server, json, random, re, shutil, sys
from build import CATS, KIND, LANGS, LEVEL, NAME, ROOT, SCOPE, STATUS, TAGLINE, USE, gains, load, status

SITE = "https://embodiedaimap.dev"
REPO = "https://github.com/weijt606/embodied-ai-map"
OUT = ROOT / "_site"
e = functools.partial(html.escape, quote=True)
JOINTS = {"model": (570.7, 124.7, 62), "dataset": (693.4, 192, 262), "simulator": (805, 123.6, 62), "framework": (914.9, 194.2, 262), "hardware": (1023.8, 125.2, 62)}
ZH_LICENCE = {"Not stated": "未说明", "Varies by model": "各模型不同", "BSD-3-Clause (package metadata only)": "BSD-3-Clause（仅包元数据）", "Per package": "各软件包分别声明", "See model LICENSE": "见模型附带的 LICENSE"}


class Lang:
    def __init__(self, lang):
        self.lang, self.i, self.pre = lang, LANGS.index(lang), "/zh" if lang == "zh" else ""

    def __call__(self, zh, en): return zh if self.lang == "zh" else en


def tear(seed, sheet, below):
    """A torn sheet-metal edge, 2400 x 72, tiling sideways. below: the sheet hangs from the top, else it rises from the bottom."""
    rnd = random.Random(seed); xs, x = [0], 0
    while x < 2370: x += rnd.choice((7, 11, 16, 24, 38, 60)) * rnd.uniform(.7, 1.3); xs.append(min(x, 2385))
    y, edge = 30.0, []
    for x in xs:
        y += rnd.uniform(-9, 9) + (30 - y) * .22; y = max(13, min(47, y)); edge.append((x, y))
    edge.append((2400, edge[0][1]))
    lip = [(x, y + rnd.uniform(2.5, 9.5)) for x, y in edge]; lip[-1] = (2400, lip[0][1])
    line = lambda pts: " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    flip = "" if below else ' transform="matrix(1 0 0 -1 0 72)"'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="2400" height="72" viewBox="0 0 2400 72"><defs><filter id="s" x="-2%" y="-50%" width="104%" height="220%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="b" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".006 .85" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .2 0 0 0 0 .23 0 0 0 0 .26 .55 0 0 0 -.19"/></filter>
<clipPath id="c"><polygon points="0,-9 {line(edge)} 2400,-9"/></clipPath><linearGradient id="m" x2="0" y2="1"><stop offset=".2" stop-color="#8d969d"/><stop offset=".5" stop-color="#fff"/><stop offset=".62" stop-color="#aeb6bb"/><stop offset=".85" stop-color="#eef1f2"/></linearGradient></defs><g{flip}>
<polygon points="0,-9 {line([(x, y + (7 if below else 3)) for x, y in lip])} 2400,-9" fill="#28333b" opacity=".34" filter="url(#s)"/>
<polygon points="0,-9 {line(lip)} 2400,-9" fill="url(#m)"/><polyline points="{line(lip)}" fill="none" stroke="#6f7a82" stroke-width=".9"/>
<polygon points="0,-9 {line(edge)} 2400,-9" fill="{sheet}"/><g clip-path="url(#c)"><rect width="2400" height="72" filter="url(#b)" opacity=".55"/></g><polyline points="{line(edge)}" fill="none" stroke="#fff" stroke-width="1.6"/><polyline points="{line([(x, y - 1.6) for x, y in edge])}" fill="none" stroke="#7d878e" stroke-width=".7" opacity=".7"/></g></svg>"""


def asset(name):
    return f"/{name}?v={hashlib.sha256((OUT / name).read_bytes()).hexdigest()[:8]}"


def page(t, path, title, desc, body, kind="page", crumbs=()):
    """Shared frame. path is the English path, such as /projects/lerobot/."""
    url = SITE + t.pre + path; other = ("" if t.pre else "/zh") + path
    data = [{"@context": "https://schema.org", "@type": "WebSite", "name": NAME[t.i], "alternateName": NAME[1 - t.i], "url": SITE + t.pre + "/", "description": TAGLINE[t.i], "inLanguage": t("zh-Hans", "en"), "sameAs": [REPO]}] if kind == "home" else []
    if crumbs:
        data.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": n, "name": a, "item": SITE + b} for n, (a, b) in enumerate([(NAME[t.i], t.pre + "/"), *crumbs], 1)]})
    ld = "".join('<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("<", "\\u003c") + "</script>" for d in data)
    nav = [(t.pre + "/#projects", t("项目", "Projects")), (t.pre + "/#robots", t("机器人", "Robots")), (t.pre + "/stars/", t("星标榜", "Star gains")), (t.pre + "/about/", t("说明", "About"))]
    here = ' aria-current="page"'
    return f"""<!DOCTYPE html>
<html lang="{t('zh-Hans', 'en')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}{path}">
<link rel="alternate" hreflang="zh-Hans" href="{SITE}/zh{path}">
<link rel="alternate" hreflang="x-default" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME[t.i]}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta name="theme-color" content="#e9ebec">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/barlow-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset('style.css')}">
{ld}
</head>
<body>
<a class="skip" href="#main">{t('跳到正文', 'Skip to content')}</a>
<header class="bar"><div class="wrap">
<a class="brand" href="{t.pre}/">{JOINT}<span>{NAME[t.i]}</span></a>
<nav aria-label="{t('主导航', 'Main')}">{''.join(f'<a href="{h}"{here if h == t.pre + path else ""}>{n}</a>' for h, n in nav)}</nav>
<a class="lang" href="{other}" lang="{t('en', 'zh-Hans')}" hreflang="{t('en', 'zh-Hans')}">{t('English', '中文')}</a>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<p>{t('许可证摘要是我们的理解，不是法律意见。兼容情况来自官方文档，我们没有实测。', 'Licence summaries are our reading, not legal advice. Compatibility comes from official documentation; we have not tested it.')}</p>
<p><a href="{t.pre}/about/">{t('说明与免责声明', 'About and disclaimer')}</a><a href="{REPO}">GitHub</a><a href="{REPO}/issues/new/choose">{t('纠错或推荐项目', 'Correct or suggest')}</a></p>
</div></footer>
</body>
</html>
"""


JOINT = '<svg viewBox="0 0 32 32" width="26" height="26" aria-hidden="true"><circle cx="16" cy="16" r="15" fill="#d5d9dc"/><circle cx="16" cy="16" r="13.4" fill="#f4f5f5"/><circle cx="16" cy="16" r="9.5" fill="#c2410c"/><circle cx="16" cy="16" r="3" fill="#f4f5f5"/></svg>'


def verdict(t, l): return f'<li class="v {l["commercial"]}"><b>{SCOPE[l["scope"]][t.i]}</b> {USE[l["commercial"]][t.i]}</li>'


def row(t, p, cat):
    tags = " ".join(f"{l['scope']}-{l['commercial']}" for l in p["licenses"])
    if all(l["commercial"] == "yes" for l in p["licenses"]): tags += " all-yes"
    s = status(p)
    return f"""<li class="row" data-cat="{p['category']}" data-use="{tags}" data-status="{s}" data-text="{e((p['name'] + ' ' + p['repo'] + ' ' + ' '.join(p['summary'].values()) + ' ' + ' '.join(p['who'])).lower())}">
<div><h4><a href="{t.pre}/projects/{p['id']}/">{e(p['name'])}</a></h4><p>{e(p['summary'][t.lang])}</p></div>
<ul class="vs" aria-label="{t('能否商用', 'Commercial use')}">{''.join(verdict(t, l) for l in p['licenses'])}</ul>
<div class="meta"><span class="st {s}">{STATUS[s][t.i]}</span><span>★ {p['snapshot']['stars']:,}</span></div>
</li>"""


def board_html(t, ps, history):
    g, by = gains(history), {p["id"]: p for p in ps}
    if not g:
        start = history[0]["date"]
        return '<p class="wait">' + t(f"从 {start} 开始记录星数，约一周后公布第一期。", f"We started recording stars on {start}. The first ranking follows about a week later.") + "</p>"
    top = [(i, n) for i, n in g[2] if i in by and n > 0][:10]; most = max((n for _, n in top), default=1)
    rows = "".join(f'<li><a href="{t.pre}/projects/{i}/">{e(by[i]["name"])}</a><span class="gauge"><i style="width:{n / most * 100:.1f}%"></i></span><b>+{n:,}</b><span class="tot">★ {by[i]["snapshot"]["stars"]:,}</span></li>' for i, n in top)
    return f'<p>{t(f"{g[0]} 到 {g[1]} 的净新增星数，前 10 名。", f"Net stars gained from {g[0]} to {g[1]}, top 10.")}</p><ol class="board">{rows}</ol>'


def home(t, ps, cs, history):
    n = {c: sum(p["category"] == c for p in ps) for c, *_ in CATS}
    joints = "".join(f'<a class="joint" href="#{c}" style="left:{(JOINTS[c][0] - 480) / 7.2:.2f}%;top:{JOINTS[c][1] / 3.2:.2f}%"><b>{n[c]}</b><span class="{"up" if JOINTS[c][2] < 100 else "down"}">{t({"framework": "框架工具", "hardware": "硬件"}.get(c, zh), {"framework": "Frameworks", "hardware": "Hardware"}.get(c, en))}</span></a>' for c, zh, en in CATS)
    robots = ""
    for c in cs:
        ready = [m["item"] for m in c["models"] if m["level"] == "ready"]
        robots += f'<a class="plate robot" href="{t.pre}/robots/{c["id"]}/"><h3>{e(c["name"])}</h3><p>{e(c["kind"][t.lang])}</p><p class="big"><b>{len(ready)}</b> {t("个模型有现成权重", "models with a ready checkpoint")}</p><p class="names">{e(t("、", ", ").join(ready))}</p></a>'
    opt = lambda v, s: f'<option value="{v}">{s}</option>'
    yes = lambda k: t(f"{SCOPE[k][0]}可商用", f"{SCOPE[k][1]}: yes")
    filters = f"""<form class="plate filters" role="search" hidden>
<label>{t('搜索', 'Search')}<input type="search" name="q" autocomplete="off" placeholder="{t('名称、厂商或用途', 'Name, maker or purpose')}"></label>
<label>{t('类别', 'Category')}<select name="cat">{opt('', t('全部', 'All'))}{''.join(opt(c, t(zh, en)) for c, zh, en in CATS)}</select></label>
<label>{t('能否商用', 'Commercial use')}<select name="use">{opt('', t('不限', 'Any'))}{opt('all-yes', t('所列部分都可商用', 'Every listed part: yes'))}{''.join(opt(k + '-yes', yes(k)) for k in ('code', 'weights', 'data', 'hardware'))}</select></label>
<label>{t('维护状态', 'Maintenance')}<select name="status">{opt('', t('不限', 'Any'))}{''.join(opt(k, v[t.i]) for k, v in STATUS.items())}</select></label>
<p class="count" aria-live="polite" data-one="{t('{n} 个项目', '{n} project')}" data-many="{t('{n} 个项目', '{n} projects')}"></p>
<button type="reset">{t('清除', 'Clear')}</button>
</form>"""
    groups = "".join(f'<section class="group" id="{c}"><h3>{t(zh, en)} <small>{n[c]}</small></h3><ul class="plate rows">{"".join(row(t, p, c) for p in sorted((p for p in ps if p["category"] == c), key=lambda p: -p["snapshot"]["stars"]))}</ul></section>' for c, zh, en in CATS)
    body = f"""<section class="hero"><div class="wrap">
<div class="say"><h1>{NAME[t.i]}</h1><p>{t('每个项目的代码、权重、数据和硬件能不能商用，能配哪些机器人，一处查清。', 'See whether the code, weights, data and hardware of each project allow commercial use, and which robots they work with.')}</p>
<p class="go"><a class="btn main" href="#projects">{t('浏览项目', 'Browse projects')}</a><a class="btn" href="#robots">{t('从机器人找模型', 'Start from a robot')}</a></p></div>
<div class="arm"><div class="pic"><img src="{asset('arm.webp')}" alt="" width="2400" height="640"></div><nav aria-label="{t('按类别浏览', 'Browse by category')}">{joints}</nav></div>
</div></section>
<section class="wrap" id="robots"><h2>{t('从机器人开始找', 'Start from a robot')}</h2><div class="two">{robots}</div></section>
<section class="wrap" id="projects"><h2>{t('项目', 'Projects')}</h2>
<p class="lead">{t('同类项目按星数排列，不是质量排名。“可商用”也要遵守署名等条款。', 'Sorted by stars within each category, which is not a quality ranking. “Yes” still means following terms such as attribution.')}</p>
{filters}{groups}<p class="empty" hidden>{t('没有符合条件的项目，试试放宽筛选。', 'No project matches. Try fewer filters.')}</p></section>
<section class="wrap" id="gains"><h2>{t('新增星标榜', 'Star gains')}</h2><div class="plate pad">{board_html(t, ps, history)}<p class="fine">{t('星标反映关注度，不代表质量、安全或适用性。', 'Stars show attention, not quality, safety or fit.')}</p></div></section>
<script src="{asset('app.js')}" defer></script>"""
    return page(t, "/", t(f"{NAME[0]}：具身智能项目、许可证与机器人兼容", f"{NAME[1]}: projects, licences and robot compatibility"), TAGLINE[t.i], body, "home")


def project(t, p, cs, ms):
    i = t.i; s = status(p); cat = {c[0]: t(c[1], c[2]) for c in CATS}[p["category"]]
    who = t("、", ", ").join(f'<a href="{e(ms[m]["url"])}">{e(ms[m]["name"][t.lang])}</a>' for m in p["maintainers"])
    lic = "".join(f"""<li class="plate lic"><div class="top"><h3>{SCOPE[l['scope']][i]}</h3><span class="v {l['commercial']}">{USE[l['commercial']][i]}</span></div>
<p class="name">{e(ZH_LICENCE.get(l['license'], l['license']) if t.lang == 'zh' else l['license'])}</p>{f"<p>{e(l['note'][t.lang])}</p>" if l['note'][t.lang] else ''}<p class="src"><a href="{e(l['source'])}">{t('查看依据', 'View source')}</a></p></li>""" for l in p["licenses"])
    uses = [(c, r) for c in cs for r in c["models"] + c["simulators"] if r["project"] == p["id"]]
    fit = "".join(f'<li><a href="{t.pre}/robots/{c["id"]}/">{e(c["name"])}</a><span>{e(r["item"])}</span><span class="lv {r["level"]}">{LEVEL[r["level"]][i].split(" ", 1)[1]}</span></li>' for c, r in uses)
    note = f'<p class="alert">{e(p["notice"][t.lang])} <a href="{e(p["notice"]["source"])}">{t("来源", "Source")}</a></p>' if p.get("notice") else ""
    body = f"""<article class="wrap detail"><p class="crumb"><a href="{t.pre}/#{p['category']}">{cat}</a></p>
<h1>{e(p['name'])}</h1><p class="lead">{e(p['summary'][t.lang])}</p>{note}
<dl class="plate spec"><div><dt>{t('维护方', 'Maintainer')}</dt><dd>{who}</dd></div><div><dt>{t('状态', 'Status')}</dt><dd><span class="st {s}">{STATUS[s][i]}</span></dd></div><div><dt>{t('最近提交', 'Last commit')}</dt><dd>{p['snapshot']['last_commit']}</dd></div><div><dt>{t('GitHub 星数', 'GitHub stars')}</dt><dd>{p['snapshot']['stars']:,}</dd></div></dl>
<p class="go"><a class="btn main" href="https://github.com/{e(p['repo'])}">{t('打开 GitHub 仓库', 'Open on GitHub')}</a></p>
<h2>{t('能否商用', 'Commercial use')}</h2><ul class="lics">{lic}</ul>
{f'<h2>{t("机器人兼容", "Robot compatibility")}</h2><ul class="plate fit">{fit}</ul>' if fit else ''}
<p class="fine">{t(f'许可证核实日期：{p["checked"]}。这是我们的理解，不是法律意见，以原文为准。', f'Licences checked on {p["checked"]}. This is our reading, not legal advice; the original text prevails.')} <a href="{REPO}/issues/new/choose">{t('报告错误', 'Report a mistake')}</a></p></article>"""
    return page(t, f"/projects/{p['id']}/", t(f"{p['name']} 能商用吗？许可证与兼容 | {NAME[0]}", f"{p['name']}: licence and commercial use | {NAME[1]}"), p["summary"][t.lang], body, crumbs=[(p["name"], f"{t.pre}/projects/{p['id']}/")])


def robot(t, c, ids):
    def table(rows):
        return '<ul class="plate compat">' + "".join(f"""<li><div><h3>{f'<a href="{t.pre}/projects/{r["project"]}/">{e(r["item"])}</a>' if r["project"] in ids else e(r["item"])}</h3><span class="lv {r['level']}">{LEVEL[r['level']][t.i].split(' ', 1)[1]}</span></div><p>{e(r['note'][t.lang])} <a href="{e(r['source'])}">{t('依据', 'Source')}</a></p></li>""" for r in rows) + "</ul>"
    ready = [m["item"] for m in c["models"] if m["level"] == "ready"]
    title = t(f"{c['name']} 能运行哪些模型？", f"Which models run on {c['name']}?")
    body = f"""<article class="wrap detail"><p class="crumb"><a href="{t.pre}/#robots">{t('机器人', 'Robots')}</a></p><h1>{e(title)}</h1>
<p class="lead">{t(f'{len(ready)} 个模型有现成权重：', f'{len(ready)} have a ready checkpoint: ')}{e(t('、', ', ').join(ready))}{t('。', '.')}</p>
<p>{t('“有现成权重”指已公开用这款机器人（或同系列）的数据训练的权重，官方文档或脚本也写了怎么运行；不保证在你的任务上有效。', '“Checkpoint available” means weights trained on data from this robot (or its series) are public, and official docs or scripts show how to run them. It does not mean they will work on your task.')}</p>
<h2>{t('模型', 'Models')}</h2>{table(c['models'])}<h2>{t('仿真器', 'Simulators')}</h2>{table(c['simulators'])}
<p class="alert">{t('机器人可能伤人或损坏物品。实机运行前先仿真，准备好急停，并遵守厂商的安全要求。', "Robots can injure people and damage property. Simulate first, keep an emergency stop ready and follow the maker's safety instructions.")}</p>
<p class="fine">{t(f'核实日期：{c["checked"]}。依据官方代码和文档，我们没有实测。“未找到资料”不等于不能用。', f'Checked on {c["checked"]} against official code and documentation; not tested by us. “Nothing found” does not mean it cannot work.')}</p></article>"""
    return page(t, f"/robots/{c['id']}/", f"{title} | {NAME[t.i]}", t(f"{c['name']} 的模型和仿真器兼容情况。有现成权重：{'、'.join(ready)}。", f"Model and simulator compatibility for {c['name']}. Ready checkpoints: {', '.join(ready)}."), body, crumbs=[(c["name"], f"{t.pre}/robots/{c['id']}/")])


def about(t, ps, ms):
    md = (ROOT / t("zh/DISCLAIMER.md", "DISCLAIMER.md")).read_text("utf-8")
    bold = lambda x: re.sub(r"[*][*](.+?)[*][*]", r"<b>\1</b>", e(x))
    items = "".join(f"<li>{bold(x)}</li>" for x in re.findall(r"^- (.+)$", md, re.M))
    who = ""
    for m in sorted(ms.values(), key=lambda m: m["name"]["en"].lower()):
        own = [p for p in ps if m["id"] in p["maintainers"]]
        links = t("、", ", ").join(f'<a href="{t.pre}/projects/{p["id"]}/">{e(p["name"])}</a>' for p in own)
        who += f'<li><a href="{e(m["url"])}">{e(m["name"][t.lang])}</a> <small>{KIND[m["type"]][t.i]}</small><span>{links}</span></li>'
    body = f"""<article class="wrap detail"><h1>{t('说明', 'About')}</h1><p class="lead">{TAGLINE[t.i]}</p>
<h2>{t('怎么收录', 'What is listed')}</h2><p>{t('代码、权重、数据或硬件设计至少有一项公开的项目。公开不等于开源：有些项目禁止商用，有些没写许可证。个人和公司用同一标准。', 'Projects that publish at least one of these: code, weights, data or hardware designs. Public does not always mean open source: some forbid commercial use and some state no licence. Individuals and companies follow the same standard.')}</p>
<p>{t('全部数据和依据都在', 'All data and sources are on')} <a href="{REPO}">GitHub</a>{t('，采用 MIT 许可。', ' under the MIT licence.')}</p>
<h2 id="maintainers">{t('维护方', 'Maintainers')}</h2><p>{t('按英文名排序，不是排名，也不代表认可。', 'In alphabetical order. Not a ranking or an endorsement.')}</p><ul class="plate who">{who}</ul>
<h2 id="disclaimer">{t('免责声明', 'Disclaimer')}</h2><ul class="terms">{items}</ul></article>"""
    return page(t, "/about/", f"{t('说明与免责声明', 'About and disclaimer')} | {NAME[t.i]}", t("收录标准、维护方目录和免责声明。", "What is listed, who maintains it, and the disclaimer."), body)


def main():
    ps, cs = load(); history = json.loads((ROOT / "data/stars.json").read_text("utf-8"))
    ms = {m["id"]: m for m in json.loads((ROOT / "data/maintainers.json").read_text("utf-8"))}; ids = {p["id"] for p in ps}
    for p in ps: p["who"] = [n for m in p["maintainers"] for n in ms[m]["name"].values()]
    if OUT.exists(): shutil.rmtree(OUT)
    shutil.copytree(ROOT / "web", OUT)
    art = re.search(r"data:image/webp;base64,([A-Za-z0-9+/=]+)", (ROOT / "assets/templates/banner-en.svg").read_text("utf-8"))[1]
    (OUT / "arm.webp").write_bytes(base64.b64decode(art))
    (OUT / "icon.svg").write_text(JOINT.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1), "utf-8")
    (OUT / "tear-down.svg").write_text(tear(11, "#dfe3e5", True), "utf-8"); (OUT / "tear-up.svg").write_text(tear(29, "#e3e6e8", False), "utf-8")
    paths = []
    def put(t, path, text):
        f = OUT / (t.pre + path).lstrip("/") / "index.html"; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text, "utf-8"); paths.append(path)
    for t in (Lang("en"), Lang("zh")):
        put(t, "/", home(t, ps, cs, history)); put(t, "/about/", about(t, ps, ms))
        put(t, "/stars/", page(t, "/stars/", f"{t('新增星标榜', 'Star gains')} | {NAME[t.i]}", t("具身智能项目每周净新增的 GitHub 星数。", "Net GitHub stars gained each week by embodied AI projects."),
            f'<article class="wrap detail"><h1>{t("新增星标榜", "Star gains")}</h1><div class="plate pad">{board_html(t, ps, history)}</div><p class="fine">{t("每周自动更新。星标反映关注度，不代表质量、安全或适用性。有的仓库还包含与机器人无关的内容，星数按整个仓库计。", "Updated automatically every week. Stars show attention, not quality, safety or fit. Some repositories also hold work unrelated to robots; stars cover the whole repository.")}</p></article>'))
        for p in ps: put(t, f"/projects/{p['id']}/", project(t, p, cs, ms))
        for c in cs: put(t, f"/robots/{c['id']}/", robot(t, c, ids))
    t = Lang("en"); (OUT / "404.html").write_text(re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n', "", page(t, "/", "Page not found | " + NAME[1], "Page not found.", '<article class="wrap detail"><h1>Page not found</h1><p class="lead">找不到页面</p><p class="go"><a class="btn main" href="/">Home</a><a class="btn" href="/zh/">中文首页</a></p></article>')).replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1), "utf-8")
    alt = lambda p: "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{x}{p}"/>' for h, x in (("en", ""), ("zh-Hans", "/zh")))
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "".join(f"<url><loc>{SITE}{x}{p}</loc>{alt(p)}</url>\n" for p in dict.fromkeys(paths) for x in ("", "/zh")) + "</urlset>\n", "utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", "utf-8")
    print(f"built {len(paths)} pages")


if __name__ == "__main__":
    main()
    if "--serve" in sys.argv:
        print("http://127.0.0.1:8765", flush=True)
        http.server.ThreadingHTTPServer.request_queue_size = 128
        http.server.ThreadingHTTPServer(("127.0.0.1", 8765), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))).serve_forever()
